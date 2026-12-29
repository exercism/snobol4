# Instructions append

## SNOBOL4 specifics

Your code in `swift-scheduling.sno` is run once for each test.
Before each run the test sets these variables:

- `INPUT.MEETINGSTART`, the start of the meeting, as `2012-02-13T09:00:00`
- `INPUT.DESCRIPTION`, the delivery date as the customer said it, such as `NOW`, `ASAP`, `EOW`, `2M` or `Q3`

Put the delivery date and time in `RESULT`, in the same form, as `2012-02-13T11:00:00`.
CSNOBOL4 has no type for dates: work the day of the week out in integers.
