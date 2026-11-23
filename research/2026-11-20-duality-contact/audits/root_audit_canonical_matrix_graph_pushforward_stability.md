# Independent audit of MPS35

20 November 2026. Reviewer: `/root`.

**Verdict: NO_GAP_FOUND for the stated local auxiliary theorem.**
The exact frozen candidate is
`notes/original_canonical_matrix_graph_pushforward_stability.md`,
Git blob `11fb2dd7d49f2de162d22c4d4c37ef58bac5981e`.
The target Holder theorem remains open.

The reviewer read the complete candidate, SPS35
`cb9290bbba64bb0a7ffe7f30e868f67fbc167e92`, and SWB35
`4f05d7bc2818091e9c0446ebdc1ee51c7161f8b4` and checked the identities
below independently. This audit covers the quantitative complete matrix
graph comparison, its admissible singular completion, and the displayed
face example. It does not cover any later claim about a rough original
coefficient row or a vanishing native interface flux.

## 1. Joint-test source comparison

In transported coordinates, let `d=v-u`, `u_s=u+s d`,
`Z_s=grad u_s`, `H_s=D^2 u_s`, and `R_s=C-partial_t u_s`.
For `J(s)=integral R_s G(t,p,Z_s)`, direct differentiation gives

    J'(s)=integral -d_t G + R_s G_z dot grad d.

Integrating the first term in time, using
`partial_t Z_s=-grad R_s`, and then integrating in normals gives

    J'(s)=integral d G_t
          +2 integral R_s G_z dot grad d
          +integral R_s d [div_p^explicit G_z+H_s:D_z^2G].

The two gradient terms have the SAME sign. The candidate correctly
retains their factor two. Explicit normal/time cutoff derivatives are
included in the test; a joint test therefore needs no product-test
density argument with uncontrolled constants.

SWB's estimate on `u+h` bounds the needed cross source--Hessian products.
In particular it bounds `integral R_s trace H_s` uniformly in `s`.
Its soft maximum construction bounds
`integral (R_u+R_v)|grad d|^2` by `C epsilon`. The local source masses
are bounded independently of a lower time derivative bound. These
facts give exactly the stated `O(sqrt(epsilon))` joint-test estimate.

For a fixed nonsmooth locally Lipschitz potential, its actual reserve
is an L1 function. Transported convolution makes this reserve converge
strongly in local L1. Thus SPS's passage from smooth source graph
integrals to the actual source graph integral is legitimate. This
fixed-potential passage is distinct from, and is not substituted for,
a native sequence limit.

## 2. Local prox map and its source

Use a convex normal patch (for example a ball or rectangle) and nested
interior supports, as allowed by the local statement. With `|grad u|<=M`
and fixed `kappa` satisfying the stated margin condition, the minimizer
of

    u(p-theta e)+theta^2/(2 kappa)

lies strictly inside the declared line interval: its stationarity
condition is `theta=kappa e dot grad u(p-theta e)`, so
`|theta|<=kappa M`. Strict convexity in theta gives uniqueness, and the
implicit derivative is invertible because
`1+kappa e^T D^2u e>=1`. The smooth prox potential is consequently
smooth and convex on the smaller patch.

For `p'=T_u(p)=p+kappa(e dot grad u(p))e`, the old point `p` is exactly
the minimizer. The envelope theorem then gives

    grad u^e(p')=grad u(p),
    partial_t u^e(p')=partial_t u(p),
    R_{u^e}(p')=R_u(p).

The source in the transformed integral is the prox potential's OWN
source with the SAME constant C. No source is transported by fiat.
The sup-norm difference of the two prox potentials is at most epsilon,
because their objectives differ by at most epsilon on a common
minimizer domain. Their values, slopes, and upper time bound remain
uniformly controlled on the enlarged patches used by SPS.

The map leaves orthogonal coordinates unchanged and is strictly
increasing along each e-line. It is injective there, with

    det DT_u=1+kappa e^T D^2u e.

The larger cutoff `b` in M16 is identically one on both possible images
of the original test support. Conversely, whenever the transformed
test is nonzero its inverse minimizer belongs to the original test
support. These two observations verify both directions of the local
change of variables and rule out an omitted boundary integral.

## 3. Complete matrix recovery

The audited exact formula is

    kappa integral R_u f(t,p,grad u) e^T D^2u e
      =integral R_{u^e} f_e(t,p',grad u^e)
       -integral R_u f(t,p,grad u).

Apply the joint-test source comparison separately to the transformed
pair and the original pair. Since kappa is fixed by local margins, its
inverse is an allowed constant. Polarization using the coordinate
directions and `(e_i+e_j)/sqrt(2)` recovers every matrix entry with the
correct off-diagonal factor. Hence arbitrary fixed smooth matrix graph
tests are controlled; the result is not confined to Hessian tests.

Returning from transported coordinates conjugates the matrix by the
fixed linear kinetic flow and changes the test smoothly. The determinant
of this flow is one because `trace B=0`. The rank-one quadratic is
transported in physical coordinates, so it has zero kinetic derivative.
The primal identity

    det(H+kappa e tensor e)-det H
       =kappa e^T cofactor(H)e

therefore has the same actual reserve at a common physical point. It
does not require that point to be an original genuine contact.

## 4. Singular completion and retained face

Positive transported convolution preserves admissibility and converges
uniformly on smaller patches for the locally Lipschitz potentials in
the theorem. The new estimate makes every pair of these approximations
Cauchy against smooth compact graph tests. SWB's local positive trace
bound supplies uniform matrix mass. This gives a unique positive
matrix-valued Radon measure, independent of the admissible smoothing.
Closed-graph convergence places its support in `z in partial_p u`.

This construction avoids the undefined product of an arbitrary L1
source with a singular Hessian. It does not silently identify that
product with the a.e. gradient graph. At a two-branch face the
regularized gradient traverses the complete physical segment, while
the reserve is `(1-theta)R_0+theta R_1`. Normal coarea yields exactly
the factor `(d tensor d)/|d|` and the theta integral in M25. In
particular the mixed-label part of an augmented face remains present.

## 5. Scope of the conclusion

For PMC's uniformly admissible duals at each finite native stage,
the full canonical matrix graph currents now have a controlled
`O(sqrt(e))` comparison against fixed smooth tests. This removes an
ambiguity in the matrix selected by regularization and preserves the
identified off-contact current.

It gives no estimate with a constant independent of a changing test's
derivatives, no transfer of a merely measurable coefficient row to a
new source point, and no smallness of the GCC signed branch-reserve
difference. The positivity floor still belongs to the full fixed-gauge
matrix. Subtracting a constant cofactor changes that matrix and cannot
be combined with an unchanged positivity assertion.

The exact target communication problem consequently remains open.
