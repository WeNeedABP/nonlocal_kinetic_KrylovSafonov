# Independent reconstruction of the factorized actual-law entropy estimates

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.

Reviewed candidates:

- `finite_rank_nonlocal_adjoint_entropy_20261027a.md` (FRA), frozen
  `2f510031b18ab0f23d485fe1b806a6c45185c454`.
- `hilbert_factorization_adjoint_entropy_20261027a.md` (HFA), frozen
  `c925537ab77f4b2a0c4c42ca44f89dcf37324e93`.

Result: **NO_GAP_FOUND in the stated auxiliary theorems.** This is an
independent reconstruction of the complete arguments, with the following
shared-development disclosure. The reviewer independently derived and
wrote the small-leg comparison WSC, which FRA explicitly credits; the
reviewer also requested FRA6's weighted-kernel and spare-moment
clarifications. The two-oblique smoothing flow, physical entropy closure,
Hilbert extension, and Walsh norm obstruction were proposed and written
by `/root/viscosity_approximation`.

## FEA1. The actual-law hypotheses and the commutator

The assertion concerns an existing conservative kinetic jump law, with
zero symmetric-truncation drift, the prescribed increment-even stable
compensator, and a finite initial beta moment for
`0<beta<min(1,sigma)`. It does not assert existence or uniqueness of a
martingale problem for every raw Borel coefficient. The factorization
bound is an additional hypothesis, not a consequence of ellipticity.

With Fourier transport `partial_t-xi.partial_eta`, multiplication by
`exp(-Q_h)` contributes `+(xi.partial_eta Q_h) exp(-Q_h)`. Direct
integration in the auxiliary direction parameter gives

    xi.partial_eta Q_h
      =(lambda/2)|eta|^sigma
       -(lambda/4)(|eta-b_1 h xi|^sigma+|eta-h xi|^sigma).

Therefore the exact flowed equation contains a remaining positive
velocity multiplier `B_h-lambda/2` and two positive oblique generators.
The signs in FRA3.4 and the kernel version FRA6.1c agree. Fixed increment
operators commute with convolution; the physical posterior labels are
frozen while h varies. No semigroup identity for the nonautonomous
family P_h is used.

## FEA2. Physical coefficient error and auxiliary payment

For `p'>=p`, splitting `b'p'-bp=b'(p'-p)+p(b'-b)` and using
`log(r)/(r-1)<=1` proves FRA2.2 with the weight `min(p,p')` on the
coefficient error. This estimate requires no density-ratio bound.

Weighted Cauchy--Schwarz gives exactly

    |delta B_eff(w)|^2 <= R sum_j D_j |delta B_j|^2.

The symmetric energy can be written using the starting density alone.
Taking the short corrective step first then pays its sole weight
mismatch through `epsilon^sigma H_(D_2)`. Applying the fixed-constant
WSC version to each label gives the constants in FRA4.1. Since every
label has oscillation at most two, the total density mismatch is
`C R^2 lambda^(-1) epsilon^sigma H_(D_2)`. A single structurally small
epsilon absorbs it into the positive oblique entropy dissipation.

At fixed physical time the exact two-solution identity has the same
normalization as FRA's definition of Q:

    -partial_h integral q_j^2/p
       =sum_i a_i Q_(D_i)(p,B_j).

The sum of these potentials weighted by D_j is at most R. Integrating
first in physical time and then in h therefore gives FRA5.6. The
positive part on the physical entropy edge is necessary and is present;
it avoids enlarging a possibly negative edge by a structural constant.
No number of labels, coefficient derivative, or time regularity enters
this payment.

## FEA3. Low-order and low-density justification

The final FRA6 contains the required justification for sigma at most
one. Conditional Gaussian covariance from separated auxiliary clock
intervals has all inverse moments. Its positive moments exist strictly
below sigma/2. Holder's inequality consequently proves, for fixed
`h_0<=h<=1`, every derivative order k, and every `gamma<sigma`,

    integral (1+|z|^gamma)|D^k K_h(z)| dz < infinity.

Weighted second-difference estimates then give the same weighted L1
control for `L_D K_h`, uniformly for bounded direction maps, and for
fixed even increment factors bounded by one. The Fourier endpoint
identity identifies the COMBINED kernel `w_v.D_(w_x)K_h` with the stated
finite combination of such generators. This proves the flowed equation
and its weighted L1 transport derivative without splitting off a
potentially divergent first velocity moment.

In Galilean coordinates `y=x-tv`, this transport derivative is an
ordinary weighted-L1 time derivative. Adding `delta g`, where
`g=c exp(-(1+|z|^2)^(gamma/2))` and `gamma=beta/2`, bounds the logarithmic
derivative by a multiple of `1+|z|^gamma`. Adding one admitted fixed
coefficient vector to the numerator retains every posterior bound and
ellipticity. The reference errors are
`O(delta(1+|log delta|))` for entropy and O(delta) for the quadratic
perspectives. The derivative bounds above justify truncating the jump
operators and then passing to their full versions; nonnegative
dissipations pass by Fatou.

The stable upper bound pays the actual maximal beta moment, and the
auxiliary smoothing preserves it uniformly for h at most one. The spare
beta moment controls gamma-weighted tails in the endpoint traces.
The fixed-h density upper bound controls positive entropy tails, while
relative entropy against g controls the negative part. Thus the
physical entropy edges are bounded by `C+C|log h|`, integrable in h.
These steps justify the order of limits: delta to zero at fixed h_0,
then h_0 to zero. No killing boundary entropy is omitted because the
proof uses conservative laws; stopped occupations inherit domination
only afterward.

Uniform integrability and lower semicontinuity give the actual phase
occupation density and its L log L bound. The projected `(t,x)` claim
follows by the explicit velocity-radius split and the beta-moment tail.
Physical time is retained in this projection.

## FEA4. The Hilbert extension and its exact limitation

For `k=<b(z),c(w)>`, `||b||<=B`, `||c||<=C`, the physical coefficient
error is bounded by `C^2` times the full vector-label Q energy. The
small-leg proof uses only a Hilbert triangle inequality and quadratic
Young inequality, so its density error is at most
`C_0 B^2 C^2 epsilon^sigma H_(D_2)`. The auxiliary vector perspective
is at most B^2. The proof consequently depends on the product `R_H=BC`
rather than the Hilbert dimension. Orthogonal finite-dimensional
projections justify its integrated identity by monotone convergence;
they need not preserve ellipticity because the physical effective
multiplier itself is not replaced by those projections.

The Walsh example is a valid obstruction to a uniform factor bound.
For `A_N=a_0 J_N+epsilon H_N`, every Hilbert factorization with pointwise
norm product R_H satisfies `||A_N||_*<=N R_H`, while the reverse nuclear
norm inequality gives `||A_N||_*>=epsilon N sqrt(N)-a_0 N`. Thus

    R_H >= epsilon sqrt(N)-a_0.

The fixed ellipticity bounds do not depend on N. Fubini allows the
finite representatives to be selected on the full-measure rectangles,
so this is also an obstruction for almost-everywhere factorizations.
It is a coefficient-complexity obstruction, not a counterexample to
regularity or actual occupation overlap.

## FEA5. Accepted scope

FRA/HFA establish a genuine actual-time occupation entropy estimate
under their explicit bounded factorization hypotheses, including
arbitrary measurable scalar amplitudes, conditional on existence of
the stated actual law. The full unrestricted radial multiplier class
does not have a structural factorization bound by HFA4. Further
deductions of hitting, Harnack, or Holder estimates must supply their
own exact geometric input. The repository's all-kernel target is not
resolved by these results.
