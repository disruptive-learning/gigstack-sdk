using System.Collections.Generic;

namespace Gigstack;

/// <summary>
/// Values sent to the API. It is a dictionary: if the API accepts a field that does not have a
/// property yet, add it by name, for example <c>input["new_field"] = 1</c>.
/// </summary>
public abstract class Input : Dictionary<string, object?>
{
    private protected Input() { }

    private protected T? Get<T>(string name) => TryGetValue(name, out var value) && value is T typed ? typed : default;
}
