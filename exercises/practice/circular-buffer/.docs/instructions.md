# Instructions

Implement a fixed-capacity circular buffer that stores integers in
first-in, first-out order.

The input contains:

- `INPUT.CAPACITY`: the positive number of items the buffer can hold.
- `INPUT.OPERATIONS`: space-separated operation tokens:
  - `W<number>` writes an item if there is room.
  - `R` reads and removes the oldest item.
  - `O<number>` writes an item, replacing the oldest item if the buffer is full.
  - `C` clears the buffer.

The result is a concatenated operation trace. A write contributes `W+` on
success or `W-` when the buffer is full. A read contributes `R<number>` for
the item read or `R-` when the buffer is empty. An overwrite contributes `O`,
and a clear contributes `C`.

For example, with capacity `2` and operations `W4 W7 R O9 R`, the result is
`W+W+R4OR7`.
