# Mark-entry faces and a fixed-row nonsummability calibration

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **MEB32**, version 1.
Status: written auxiliary identity and method calibration; independent audit
requested. This is not a counterexample to the target, a native sharp pair,
or a signed original-history inequality.

## 1. Purpose and exact dependencies

RPI32 supplies a genuine dimension-independent Hilbert-valued coefficient
Jensen gap and a half-amplitude reverse score estimate. It leaves the moving
physical mark cutoff to be paid. This note computes that payment exactly,
then shows that its critical logarithmic divergence can occur for one fixed
admissible coefficient row and one fixed probability prior. It is not merely
the sum of unrelated rows or a loose upper bound.

The load-bearing observer is ESA32, version 1,
`alternative_ellipsoidal_stable_observer_order.md`, Git blob
`f62de89599575efcea80db24bdf6bf9f42a02522`. Its dimension-one phase law is

    P_(theta,h) hat(xi,eta)
       =exp[-theta h(h^2 xi^2+eta^2)^(sigma/2)].          (MEB1)

At fixed theta this law is increasing in convolution order as h increases,
by ESA32. The RPI32 source inspected was
`root_global_coefficient_jensen_gap.md`, blob
`a78d0ff5da41a1e8a4c3ff2fc4fd29ce95cea5c3`.
The present proof does not assume an unproved physical-current consequence
of that source. The older HBE,
`research/2026-10-28-continuation/row_hilbert_infinite_band_example.md`, blob
`24b8e26bcf13161d92a04be93a8bc119872fe8d7`, is relevant provenance: it used
infinitely many radial bands to obstruct a stronger coefficient factorization.
The new feature here is the exact observation-scale matching and the actual
coefficient-potential age integral.

Throughout, `0<sigma<2`, `nu(dw)=|w|^(-d-sigma)dw`, and `L>1` is fixed.
Put

    rho(h)=h^(1/sigma),       a=(2-sigma)/sigma>0.

## 2. Exact fixed-mark telescope and its birth faces

Let `F_w(h)>=0` be measurable in w,h and nonincreasing in h, for every
fixed mark w. No differentiability is required. The normalized small-mark
age expression is

    I_epsilon(R)
      =int_epsilon^R h^(-1-a)
         int_(|w|<=rho(h)) |w|^2 [F_w(h)-F_w(Lh)]nu(dw) dh. (MEB2)

The natural mark-entry age is `h_w=|w|^sigma`. Tonelli gives the exact
decomposition

    I_epsilon(R)
      =int_(|w|<=rho(R)) |w|^2
          int_(h0(w))^R h^(-1-a)[F_w(h)-F_w(Lh)]dh nu(dw),
    h0(w)=max(epsilon,h_w).                               (MEB3)

For `h0<=R/L`, the inner integral is exactly

    int_h0^(Lh0) h^(-1-a)F_w(h)dh
      +(1-L^a)int_(Lh0)^R h^(-1-a)F_w(h)dh
      -L^a int_R^(LR) h^(-1-a)F_w(h)dh.                   (MEB4)

The second and third terms have favorable signs. Therefore

    int_h0^R h^(-1-a)[F_w(h)-F_w(Lh)]dh
      <=[(1-L^(-a))/a] h0^(-a) F_w(h0).                 (MEB5)

If `h0>R/L`, one bounds the original integral by its first positive part,
`F_w(h0) int_h0^R h^(-1-a)dh`; the same bound (MEB5) follows because
`R<Lh0`. Thus no reversed integration interval is silently dropped.

The resulting upper bound has two distinct fine faces:

    I_epsilon(R) <= C_(a,L) [
       epsilon^(-a) int_(|w|<=rho(epsilon)) |w|^2 F_w(epsilon)nu(dw)
       +int_(rho(epsilon)<|w|<=rho(R)) |w|^sigma
                                      F_w(|w|^sigma)nu(dw)]. (MEB6)

Here the power at the second face is exactly

    |w|^2 (|w|^sigma)^(-a)=|w|^sigma.                     (MEB7)

In polar coordinates, `|w|^sigma nu(dw)` is a constant angular measure
times `dr/r`. Thus finiteness of a fixed feature measure such as
`min(1,|w|^2)nu(dw)` does not by itself sum these entry faces.
The sign in (MEB4) is useful: after a fixed mark has entered, its weight
does telescope favorably. The unresolved payment lies at the new entries.

Equation (MEB6) alone would only diagnose an inadequate upper bound. The
next sections prove actual logarithmic divergence of (MEB2), with one fixed
admissible row supplying every `F_w`.

## 3. One fixed positive increment-even row

Work in velocity dimension d=1, fix `0<lambda<Lambda`, and set

    a0=(lambda+Lambda)/2,       kappa=(Lambda-lambda)/4.
    r_n=2^(-n),   k_n=2^n,   A_n={r_n/2<|w|<=r_n}, n>=1.

For each n choose an even measurable `b_n:A_n->{-1,1}`. Taking `b_n=1`
already proves all of Sections 4--6. A useful optional choice, used in
Section 7, is the following cancellation convention. Let `u_* in (1/2,1)`
split the positive measure `(1-cos u)u^(-1-sigma)du` into equal halves on
`(1/2,1)`, and put

    b_n(w)=1 if k_n|w|<=u_*, and -1 otherwise.             (MEB8)

Then

    int_(A_n) b_n(w)(1-cos(k_n w))nu(dw)=0.                (MEB9)

Define, once and for all on the full line of physical marks,

    q(v,w)=a0+kappa b_n(w)cos(k_n v),       w in A_n;
    q(v,w)=a0,                            w outside union_n A_n. (MEB10)

This is a single time-independent Borel row. It is even in w, periodic in
v with period `2pi`, and lies in `[lambda,Lambda]`. Its full kinetic kernel
`K(t,x,v,v')=q(v,v'-v)|v'-v|^(-1-sigma)` satisfies the exact ellipticity and
increment-evenness assumptions of the target. No source-receiver symmetry
is asserted. The construction requires genuine contrast `lambda<Lambda`.

## 4. A fixed probability prior and ordinary Euclidean observations

Fix `1<p<=3/2`, `theta>0`, and one smooth positive probability density
`F` on R^2 with `F in Lp`; a normalized Gaussian suffices. Neither F nor q
depends on the observation age or the lower cutoff epsilon. For the
ordinary R^2 observer (MEB1), set

    f_h=F*P_(theta,h),
    Q_h^w=(F q(.,w))*P_(theta,h),
    V_w(h)=int_(R^2) (Q_h^w)^2 f_h^(p-2)dy.               (MEB11)

The scalar `q(.,w)` acts on the velocity coordinate of the latent phase.
Because `lambda f_h<=Q_h^w<=Lambda f_h`, these are finite, nonnegative
potentials, bounded by `Lambda^2 ||F||_p^p`. Convexity of
`Phi_p(f,Q)=Q^2 f^(p-2)` for `1<p<2`, together with the convolution order
in ESA32 for d=1, proves that each fixed-mark `V_w(h)` is nonincreasing.
Thus these are valid `F_w` for Section 2, with no compactification of phase
space and no infinite-mass prior.

Write `M_p=int F^p>0`. For `w in A_n` and `h=tau r_n^sigma`, the precise
asymptotic is

    V_w(tau r_n^sigma)
       =M_p [a0^2+(kappa^2/2)exp(-2theta tau)]+o(1),       (MEB12)

as n tends to infinity. The error is uniform for tau in any compact subset
of `(0,infinity)` and for both possible signs of `b_n(w)`.

Proof. Let

    g_(n,h)=(F cos(k_n v))*P_(theta,h).

The observer laws concentrate at zero as h decreases to zero, uniformly
when `h=tau r_n^sigma` and tau ranges over a fixed compact interval.
Translation continuity in Lp therefore gives `f_h->F` in Lp uniformly on
that interval. The same translation argument with an oscillatory factor
gives the more informative estimate

    ||g_(n,h)-exp(-theta h k_n^sigma) F cos(k_n v)||_p
      <=int ||F(.-z)-F||_p P_(theta,h)(dz) ->0.             (MEB13)

Indeed apply the inequality first to the complex exponential: factor out
`exp(i k_n y_v)` and use the exact characteristic function at `(0,k_n)`.
The bound is independent of the oscillation frequency, since the residual
factor has modulus one. At `h=tau r_n^sigma` its multiplier is
`exp(-theta tau)`.

To pass this Lp information to potentials, use the closed convex cone
`C={(f,g):f>=0, |g|<=f}`. Each of

    f^p,       f^(p-1)g,       f^(p-2)g^2

extends continuously by zero at `(0,0)` on C. Its differential on C away
from zero has size at most `C_p f^(p-1)`. Integrating on a segment in C
and applying Holder proves L1 continuity of these expressions under Lp
convergence of their two arguments. This avoids division by a lower bound
for F or for f_h. Both `(f_h,g_(n,h))` and
`(F,exp(-theta tau)F cos(k_n v))` belong to C.

Expanding the square in (MEB11) gives

    V_w(h)=a0^2 int f_h^p
       +2a0 kappa b_n(w) int f_h^(p-1)g_(n,h)
       +kappa^2 int f_h^(p-2)g_(n,h)^2.                    (MEB14)

The Riemann--Lebesgue lemma applied to `F^p in L1(R^2)` gives

    int F^p cos(k_n v)->0,
    int F^p cos(k_n v)^2 -> M_p/2.

Together with (MEB13) and the cone estimate, this proves (MEB12), including
the stated uniformity.

## 5. Actual divergence of the normalized small-mark age sum

In (MEB2), set `F_w=V_w`. Choose

    h_n=r_n^sigma,       C_sigma=2^(sigma/2)>1,
    I_n=[h_n,C_sigma h_n].                               (MEB15)

These age intervals are disjoint. For `h=tau h_n in I_n`, the whole annulus
`A_n` belongs to the small-mark set `|w|<=rho(h)`. Formula (MEB12), applied
uniformly at tau and L tau, shows that for all sufficiently large n and
every `w in A_n`,

    V_w(h)-V_w(Lh)
       >=(kappa^2 M_p/4)
          min_(1<=tau<=C_sigma)
             [exp(-2theta tau)-exp(-2theta L tau)]
       =:c_0>0.                                         (MEB16)

The minimum is strictly positive because `L>1` and the interval is compact.
All other marks have nonnegative drops, by the monotonicity in Section 4.
Finally,

    int_(A_n) |w|^2 nu(dw)
       ={2[1-2^(-(2-sigma))]/(2-sigma)} r_n^(2-sigma).     (MEB17)

Since `h^(-a) r_n^(2-sigma)>=C_sigma^(-a)` on I_n, it follows that

    h^(-a) int_(|w|<=rho(h)) |w|^2
                          [V_w(h)-V_w(Lh)]nu(dw) >=c_1>0 (MEB18)

on every sufficiently fine I_n. Their logarithmic lengths are all
`log C_sigma`; their number above epsilon grows proportionally to
`log(1/epsilon)`. For any fixed R>0, therefore,

    I_epsilon(R) >= c_2 log(1/epsilon)-C_R ->infinity.     (MEB19)

Here `c_1,c_2>0` may depend on the displayed fixed parameters and F, but
not on n or epsilon. This proves nonsummability for one fixed admissible
row and one fixed finite probability prior, using precisely the same
coefficient label at the two compared ages.

## 6. Why a finite unnormalized Hilbert feature does not pay this sum

Let `m(w)=min(1,|w|^2)` and

    H=L2(m(w)nu(dw)).

For d=1 its mark mass is `Z=2/(2-sigma)+2/sigma<infinity`. The complete
latent row `v -> q(v,.)` is a bounded H-valued feature. At every h,

    V_H(h)=int f_h^(p-2) ||Q_h^.||_H^2dy
       =int m(w)V_w(h)nu(dw)
       <=Z Lambda^2 M_p.                                (MEB20)

Tonelli justifies the identity. The same bound holds at the unobserved
fine endpoint h=0. The potential is nonincreasing in h, and its total
available drop is finite. Nevertheless (MEB19) diverges. Thus there is no
uniform estimate of this normalized moving-cutoff age expression solely
by the finite endpoint budget (MEB20). A coefficient count or a finite
Hilbert norm does not replace the missing mark-entry payment.

This does not contradict RPI32: its coefficient feature and its underlying
mark measure must be kept the same in the comparison, and its score factor
is explicit. It also does not contradict the exact convolution comparisons
of ESA32 or the local power canonical paths of CPE32. The failed extra step
would be to sum the physical scale-normalized cutoff without its entry
faces.

## 7. Optional actual-law realization and an exact stationary calibration

The oscillatory row need not be viewed as only an arbitrary frozen array.
With the cancellation choice (MEB8), it has an elementary actual-law
realization whose velocity modulo `2pi` remains uniform. This additional
fact is not needed for (MEB19), which already uses ordinary R^2 observations.

For every smooth periodic test phi, integration in the uniform velocity
measure gives

    int_(T) L_q phi(v) dv/(2pi)=0,
    L_q phi(v)=(1/2)int delta_w^2 phi(v) q(v,w)nu(dw).      (MEB21)

The constant part vanishes by translation invariance. On A_n, changing
variables in the two translates of phi reduces the remaining integral
to a multiple of
`int_(A_n)b_n(w)(cos(k_n w)-1)nu(dw)`, which is zero by (MEB9).
All exchanges and the sum over n are justified by
`|delta_w^2 phi|<=C min(|w|^2,1)` and the bounded row.

Here is a direct construction, so (MEB21) is not used as a bare formal
invariance assertion. Let q_N agree with q on A_1 through A_N and equal
a0 elsewhere. On the complement of these finitely many annuli, run the
translation-invariant Levy process of rate `a0 nu`. On their finite-measure
union, interlace state-dependent jumps of rate `q_N(v,w)nu(dw)` by thinning
the rate `Lambda nu` Poisson measure. This gives a conservative Feller
process on R. On the velocity torus, its generator is the translation-
invariant complement generator plus a bounded continuous jump operator.
The uniform measure annihilates each operator, the latter by (MEB9).
The bounded-perturbation Duhamel formula therefore preserves that measure:
in the formula `S_t=T_t+int_0^t T_s B S_(t-s)ds`, its left integral is
uniform, since the uniform measure is T-invariant and annihilates B.

These full R processes are tight uniformly in N. Indeed splitting marks
at radius r, the large-jump rate is at most `C r^(-sigma)`, and the stopped
small-jump martingale has second moment at most `C t r^(2-sigma)`.
Doob's inequality gives the usual maximal tail bound
`P(sup_(u<=t)|V_u-V_0|>r)<=C t r^(-sigma)`; the identical conditional bound
gives Aldous tightness. For every bounded C2 test, the difference between
the q_N and q generators is uniformly at most
`C ||phi''||_infinity r_N^(2-sigma)`. Each finite-N generator applied to a
test is continuous, so their uniform limit is continuous. Passing the
martingale identities through tightness gives an actual conservative
martingale solution with row q. The same increment bound excludes jumps
at any fixed deterministic time, so the uniform modulo-velocity marginals
pass to the limit. No uniqueness of this martingale problem is claimed.

Take V_0 uniform on `[0,2pi)`, take X_0 independently uniform on `[0,2pi)`,
and set `X_t=X_0+int_0^t V_u du` on the genuine Euclidean phase space.
Conditioning on the velocity path shows that `X_t mod 2pi` is uniform and
independent of `V_t mod 2pi`. Hence the wrapped phase law is Haar at every
deterministic physical time. The actual physical path is not a torus
kinetic path: V remains a real velocity in the transport equation.

If one separately wraps the independent observer (MEB1), the normalized
Haar observation density is exactly one, and for `w in A_n` the observed
coefficient is exactly

    a0+kappa b_n(w)exp(-theta h k_n^sigma)cos(k_n y_v).

Its potential is exactly

    a0^2+(kappa^2/2)exp(-2theta h k_n^sigma).               (MEB22)

This checks the scale calculation with no asymptotic errors, at every
physical time of an actual full-tail row process. The wrapped observation
is only this additional calibration; it is not substituted for the
Euclidean observation used in Sections 4--6.

## 8. Boundary of the conclusion and the next mathematical obligation

This result is a counterexample to a proposed generic *coefficient-feature
summation bound*. It is not a classical solution counterexample. There is
no sharp blow-up profile, no two-label native source packet, and no claim
that the positive potential envelope equals the signed physical current.
In the optional stationary calibration, a constant wrapped density can
have zero physical density derivative even though the coefficient-feature
loss stays positive at every matching age; this is precisely why a signed
current can have cancellation not represented by its absolute envelope.

The next useful action is to identify a paid identity that combines each
mark's entry face with the native source, the density current, or a
coefficient-diagonal cancellation. A generic bounded Hilbert feature,
even together with RPI32 and exact observer convolution order, cannot alone
perform that summation.
