## Hint 1

Write the `SELECT` first and print its result for one month. Then wrap it in `COPY ( ... ) TO ...`.

## Hint 2

The month filter is `strftime(check_in, '%Y-%m') = $month`. Pass both parameters in one dictionary. Count the rows by reading the new file.

## Hint 3

`COPY (SELECT booking_id, check_in, nights, amount_vnd FROM bookings WHERE status = 'confirmed' AND strftime(check_in, '%Y-%m') = $month ORDER BY booking_id) TO $out (FORMAT parquet)` with `{"month": month, "out": out_path}`. Then `SELECT COUNT(*) FROM read_parquet($out)`.
