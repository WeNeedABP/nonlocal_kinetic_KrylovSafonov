# Independent audit of the scalar Cauchy-order crossing extension

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Verdict: **NO_GAP_FOUND** in SCE1--3 of
`carrier_packing_scalar_cauchy_crossing_endpoint.md`, exact blob
`c827d80f6594e04e92f894a8a304df80f066545b`.

At sigma=1 the logarithmic Gaussian source is exactly

    A_1(u)=sqrt(pi/2) exp(-(u+1)^2/2)>0.

The shifted Gaussian logarithmic derivative is `D(u+1)`, so
`H(u)=u[1-uD(u+1)]` tends to one at both ends. Its nonpositive
set is compact. On a compact interval containing that set, a
sufficiently small positive b makes
`lambda A_1+(b/2)H` strictly positive. Outside, both terms are
positive; the tail limit is b/2. Thus its global minimum is positive.
Because A_1 is positive everywhere, replacing lambda by any
`a in [lambda,Lambda]` only increases this q=0 expression. This
is the key scalar property, and it is valid at every finite contrast.

I separately checked the uniform tail step across sigma-q=1.
For nu in a compact subset of (0,2), split

    integral_0^infinity exp(-xi^2/2) cos(z xi) xi^(nu-1) dxi

at `xi=1/|z|`. The first piece is `O(|z|^-nu)` uniformly. Two
integrations by parts on the second piece give boundary terms of
the same order; the remaining second derivative integral is
`O(|z|^(2-nu))` before multiplication by `|z|^-2`. Constants are
uniform near nu=1. Thus there is no hidden singular constant at
the Cauchy order. Combined with the continuous normalized cosine
coefficient of E_q, this proves the printed uniform signed bound
for `L_sigma E_q/q` on both sides of q=0.

The Gaussian tail expansion retains its factor q before division,
and gives the positive transport term
`T_q E_q/q=(1/k)|u|^q+O(|u|^(q-1))` uniformly in a sufficiently
small two-sided power interval and order neighborhood. Choose the
tail cutoff using the fixed finite upper amplitude Lambda and b;
then choose the order and power neighborhoods by compact uniform
continuity. This order of choices proves SCE2. There is no demand
that the interval work uniformly as the contrast tends to infinity.

The odd cost has the NPT absolute Gaussian-profile bound. A large
fixed M_* therefore gives the signed positive generator, while
`(M_*/q)E_q+O_q<=0` for q<0. The stated restrictions on q give
the D-then-Y regularization and the buffered/conditional negative
moments. This uses the directly smoothed Gaussian-profile proof;
it does not incorrectly convolve an unregularized singular power
when q-sigma<=-1. The positive power interval supplies the other
CIE weight. Finite large-mark errors and fixed isotropic projections
retain exactly the previously proved scope.

Together with SCL9, the consequence can be stated as follows: for
each finite scalar amplitude interval there is delta>0 such that
all orders `0<sigma<1+delta` have these buffered linear/negative
trace, conditional exponential crossing-count, and BV-rank
conclusions. The constants and available negative exponent may
depend on the order and on the amplitude interval. This is a
proper scalar-mark class; arbitrary mark-dependent contrast and
the source-to-trace/Holder obligations remain unresolved.
