# A call to a method that shares its name with a field reads the field instead

A class may declare a private field and a public method of the same name: the
declaration is accepted. A call of that method from outside the class,
`list.items()`, is resolved to the field rather than the method and refused
with MER_TYP_035 ("Field 'items' of class 'SortedList' is Private and cannot be
accessed from here"). When the field is public the same call is refused as
"Expression is not callable". The call should reach the method, or, if a field
and a method may not share a name, the declaration should be refused where it
is written.

```miri
class Counter
    private var count int

    fn init()
        self.count = 3

    public fn count() int
        self.count

fn main()
    let counter = Counter()
    println(f"{counter.count()}")
```
