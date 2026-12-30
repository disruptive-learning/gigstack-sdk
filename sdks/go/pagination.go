package gigstack

import (
	"context"
	"encoding/json"
	"fmt"
)

// PaginationStyle identifies one of the four pagination contracts used across
// gigstack API v2 list and search endpoints.
type PaginationStyle string

const (
	// PaginationStyleNext paginates using ?next=<token> and response field "next".
	PaginationStyleNext PaginationStyle = "next"
	// PaginationStyleCursor paginates using ?cursor=<token> and response field "next_cursor".
	PaginationStyleCursor PaginationStyle = "cursor"
	// PaginationStylePage paginates using ?page=<n> and response fields "found", "page", "per_page".
	PaginationStylePage PaginationStyle = "page"
	// PaginationStyleStartingAfter paginates using ?starting_after=<token> and response field "next".
	PaginationStyleStartingAfter PaginationStyle = "starting_after"
)

// Page holds a single page of results along with all top-level pagination metadata.
type Page[T any] struct {
	Data         []T            `json:"data"`
	HasMore      bool           `json:"has_more"`
	Next         string         `json:"next,omitempty"`
	NextCursor   string         `json:"next_cursor,omitempty"`
	TotalResults *int           `json:"total_results,omitempty"`
	Found        *int           `json:"found,omitempty"`
	Page         *int           `json:"page,omitempty"`
	PerPage      *int           `json:"per_page,omitempty"`
	Meta         map[string]any `json:"meta,omitempty"`
}

// DecodePage converts a Page[Object] into a strongly typed Page[T].
func DecodePage[T any](p *Page[Object]) (*Page[T], error) {
	if p == nil {
		return nil, nil
	}
	items := make([]T, len(p.Data))
	for i, obj := range p.Data {
		decoded, err := Decode[T](obj)
		if err != nil {
			return nil, fmt.Errorf("gigstack: decode page item %d: %w", i, err)
		}
		items[i] = decoded
	}
	return &Page[T]{
		Data:         items,
		HasMore:      p.HasMore,
		Next:         p.Next,
		NextCursor:   p.NextCursor,
		TotalResults: p.TotalResults,
		Found:        p.Found,
		Page:         p.Page,
		PerPage:      p.PerPage,
		Meta:         p.Meta,
	}, nil
}

// parsePage parses a paginated API v2 response while preserving all top-level
// metadata fields (next, next_cursor, has_more, total_results, found, page, per_page, etc.).
func parsePage(raw any) (*Page[Object], error) {
	page := &Page[Object]{
		Data: []Object{},
	}
	if raw == nil {
		return page, nil
	}

	m, ok := raw.(map[string]any)
	if !ok {
		if arr, ok := raw.([]any); ok {
			page.Data = toObjectSlice(arr)
			return page, nil
		}
		return page, nil
	}

	// Some endpoints wrap list payload inside top-level {"success": true, "data": {"items": [...], "next_cursor": ...}}
	// or {"success": true, "data": {"data": [...], "has_more": ..., "next_cursor": ...}}.
	source := m
	if inner, ok := m["data"].(map[string]any); ok {
		if _, hasItems := inner["items"]; hasItems {
			source = mergeMaps(m, inner)
		} else if _, hasInnerData := inner["data"]; hasInnerData {
			source = mergeMaps(m, inner)
		}
	}

	if arr, ok := source["data"].([]any); ok {
		page.Data = toObjectSlice(arr)
	} else if arr, ok := source["items"].([]any); ok {
		page.Data = toObjectSlice(arr)
	}

	if hm, ok := source["has_more"].(bool); ok {
		page.HasMore = hm
	}
	if next, ok := source["next"].(string); ok {
		page.Next = next
	}
	if nc, ok := source["next_cursor"].(string); ok {
		page.NextCursor = nc
	}
	if tr, ok := asIntPtr(source["total_results"]); ok {
		page.TotalResults = tr
	}
	if found, ok := asIntPtr(source["found"]); ok {
		page.Found = found
	}
	if pg, ok := asIntPtr(source["page"]); ok {
		page.Page = pg
	}
	if pp, ok := asIntPtr(source["per_page"]); ok {
		page.PerPage = pp
	}

	// If next_cursor is present and has_more wasn't explicitly set to false, infer HasMore.
	if _, explicitHasMore := source["has_more"]; !explicitHasMore {
		if page.NextCursor != "" || page.Next != "" {
			page.HasMore = true
		} else if page.Found != nil && page.Page != nil && page.PerPage != nil && *page.PerPage > 0 {
			page.HasMore = (*page.Page)*(*page.PerPage) < *page.Found
		}
	}

	known := map[string]bool{
		"data": true, "items": true, "has_more": true, "next": true,
		"next_cursor": true, "total_results": true, "found": true,
		"page": true, "per_page": true, "success": true, "message": true,
		"timestamp": true,
	}
	for k, v := range source {
		if known[k] {
			continue
		}
		if page.Meta == nil {
			page.Meta = make(map[string]any)
		}
		page.Meta[k] = v
	}

	return page, nil
}

func mergeMaps(outer, inner map[string]any) map[string]any {
	merged := make(map[string]any, len(outer)+len(inner))
	for k, v := range outer {
		if k == "data" {
			continue
		}
		merged[k] = v
	}
	for k, v := range inner {
		merged[k] = v
	}
	return merged
}

func toObjectSlice(arr []any) []Object {
	out := make([]Object, 0, len(arr))
	for _, item := range arr {
		switch v := item.(type) {
		case Object:
			out = append(out, v)
		case map[string]any:
			out = append(out, Object(v))
		default:
			out = append(out, Object{"value": v})
		}
	}
	return out
}

func asIntPtr(v any) (*int, bool) {
	if v == nil {
		return nil, false
	}
	switch n := v.(type) {
	case float64:
		i := int(n)
		return &i, true
	case int:
		i := n
		return &i, true
	case int64:
		i := int(n)
		return &i, true
	case json.Number:
		if i64, err := n.Int64(); err == nil {
			i := int(i64)
			return &i, true
		}
	}
	return nil, false
}

// PageFetcher fetches a single page given query parameters.
type PageFetcher[T any] func(ctx context.Context, params Params) (*Page[T], error)

// PageIterator lazily iterates over items across multiple API pages.
type PageIterator[T any] struct {
	ctx           context.Context
	style         PaginationStyle
	baseParams    Params
	fetch         PageFetcher[T]
	currentPage   *Page[T]
	index         int
	started       bool
	done          bool
	err           error
	current       T
	currentPageNo int
	lastCursor    string
}

// NewPageIterator creates a PageIterator for any of the four API v2 pagination styles.
func NewPageIterator[T any](ctx context.Context, style PaginationStyle, params Params, fetch PageFetcher[T]) *PageIterator[T] {
	cloned := cloneParams(params)
	startPage := 1
	if cloned != nil {
		if p, ok := asIntPtr(cloned["page"]); ok && p != nil && *p > 0 {
			startPage = *p
		}
	}
	return &PageIterator[T]{
		ctx:           ctx,
		style:         style,
		baseParams:    cloned,
		fetch:         fetch,
		index:         -1,
		currentPageNo: startPage,
	}
}

// Next advances the iterator to the next item, transparently fetching the next
// page from the API when needed. It returns false when iteration completes or errors.
func (it *PageIterator[T]) Next() bool {
	if it == nil || it.done || it.err != nil {
		return false
	}

	if it.started && it.currentPage != nil && it.index+1 < len(it.currentPage.Data) {
		it.index++
		it.current = it.currentPage.Data[it.index]
		return true
	}

	for {
		nextParams, canFetch := it.nextPageParams()
		if !canFetch {
			it.done = true
			return false
		}

		page, err := it.fetch(it.ctx, nextParams)
		if err != nil {
			it.err = err
			it.done = true
			return false
		}
		it.started = true
		it.currentPage = page
		it.index = -1

		if page == nil || len(page.Data) == 0 {
			it.done = true
			return false
		}

		if it.style == PaginationStylePage {
			if page.Page != nil && *page.Page > 0 {
				it.currentPageNo = *page.Page
			}
		}

		it.index = 0
		it.current = page.Data[0]
		return true
	}
}

// Current returns the current item after a successful call to Next.
func (it *PageIterator[T]) Current() T {
	return it.current
}

// Page returns the most recently fetched Page.
func (it *PageIterator[T]) Page() *Page[T] {
	if it == nil {
		return nil
	}
	return it.currentPage
}

// Err returns the first error encountered during iteration, if any.
func (it *PageIterator[T]) Err() error {
	if it == nil {
		return nil
	}
	return it.err
}

// Collect drains the iterator and returns all items across all pages.
func (it *PageIterator[T]) Collect() ([]T, error) {
	var all []T
	for it.Next() {
		all = append(all, it.Current())
	}
	if err := it.Err(); err != nil {
		return nil, err
	}
	return all, nil
}

func (it *PageIterator[T]) nextPageParams() (Params, bool) {
	if !it.started {
		return cloneParams(it.baseParams), true
	}
	p := it.currentPage
	if p == nil || len(p.Data) == 0 {
		return nil, false
	}

	nextParams := cloneParams(it.baseParams)
	if nextParams == nil {
		nextParams = Params{}
	}

	switch it.style {
	case PaginationStyleNext:
		if !p.HasMore || p.Next == "" || p.Next == it.lastCursor {
			return nil, false
		}
		it.lastCursor = p.Next
		nextParams["next"] = p.Next
		return nextParams, true

	case PaginationStyleCursor:
		if !p.HasMore || p.NextCursor == "" || p.NextCursor == it.lastCursor {
			return nil, false
		}
		it.lastCursor = p.NextCursor
		nextParams["cursor"] = p.NextCursor
		return nextParams, true

	case PaginationStyleStartingAfter:
		if !p.HasMore || p.Next == "" || p.Next == it.lastCursor {
			return nil, false
		}
		it.lastCursor = p.Next
		nextParams["starting_after"] = p.Next
		return nextParams, true

	case PaginationStylePage:
		curPage := it.currentPageNo
		if p.Page != nil && *p.Page > 0 {
			curPage = *p.Page
		}
		if p.Found != nil {
			perPage := len(p.Data)
			if p.PerPage != nil && *p.PerPage > 0 {
				perPage = *p.PerPage
			}
			if curPage*perPage >= *p.Found {
				return nil, false
			}
		} else if !p.HasMore {
			return nil, false
		}
		it.currentPageNo = curPage + 1
		nextParams["page"] = it.currentPageNo
		return nextParams, true

	default:
		return nil, false
	}
}

func cloneParams(p Params) Params {
	if p == nil {
		return nil
	}
	out := make(Params, len(p))
	for k, v := range p {
		out[k] = v
	}
	return out
}
