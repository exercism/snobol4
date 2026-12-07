# Introduction

A circular buffer stores a queue in a fixed-size area and wraps its read and
write positions back to the beginning when they reach the end. It preserves
first-in, first-out order while reusing storage as items are read.

When full, a normal write must fail. An overwrite instead discards the oldest
item and appends the new one. Clearing removes all items and resets the buffer
to its empty state.
