# GPU matrix multiplication in Miri

Matrix multiplication computes the product of an m-by-n matrix and an n-by-p
matrix, an m-by-p matrix whose entry (row, column) is the dot product of that row
of the first matrix with that column of the second. Every entry is independent of
the others, so on a graphics processor each entry can be computed by its own
thread at the same time. Also called matrix product or GEMM in the dense linear
algebra literature. Write it in the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU programming.

The task is one function that runs on the device, on matrices of 32-bit floats
stored flat in row-major order. The dimensions are value parameters:

- `device_matrix_multiplication(left, right)` takes `left`, a `Rows`-by-`Inner`
  matrix, and `right`, an `Inner`-by-`Columns` matrix, each as a fixed-size array
  of its entries. Entry (row, column) of a matrix with `width` columns is at
  index `row * width + column`. It returns the `Rows`-by-`Columns` product as a
  flat array in the same order.

An inner dimension of zero gives a product of zeros. The arrays passed in are
never changed.

The cost is O(rows × inner × columns) multiplications, the same count as the
sequential definition. The work is spread over one thread per entry of the
product, so the depth is O(inner): the dot product itself is a loop inside each
thread. The product needs O(rows × columns) memory on the device.

---

Solution: [`device_matrix_multiplication.mi`](device_matrix_multiplication.mi) · Tests: [`device_matrix_multiplication_test.mi`](device_matrix_multiplication_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
