# The age direction converts the aged source into exact entropy damping

Date: 2026-10-30. Author: /root/sharp_current.
The author proposed the joint age-direction identity; the parent
independently reconstructed it and supplied the truncated-entropy
damping below. Status: exact auxiliary identity; independent audit
requested. No unsmoothed entropy or commutator bound is claimed.

Input: RTE, `scalar_recent_base_transport_entropy_identity.md`,
`f7feeb2443fc758a98eab3fa57169c9739912b00`, read in full. Its actual
birth continuations, retained source window, local absolute flux and
physical boundary conventions are retained.

## RAD1. Exact joint physical-time/age equation

Write n_delta for the normalized age-in-(0,delta) base cohort and
lambda_delta for its exact age-delta base endpoint measure, retaining
physical observation time. For every compact base test phi,

    delta n_delta(phi)
      =int birth(ds,dx,dv) int_0^delta
                  E_(s,x,v)[phi(s+h,X_(s+h))]dh.

The birth measure is finite and all retained births admit the relevant
positive horizon. Fundamental calculus in the AGE variable therefore
gives, distributionally for 0<delta<delta_max,

    partial_delta(delta n_delta)=lambda_delta.          (RAD1.1)

Combining this with RTE1.2 proves

    (partial_t+partial_delta)n_delta+div_x K_delta
                        =(lambda0-n_delta)/delta.       (RAD1.2)

The denominator population still satisfies
`partial_t m+div_x J=lambda` and is independent of delta. Equation
(RAD1.2) retains an age boundary at delta=0; no entropy trace there is
inferred merely by writing this equation.

## RAD2. Positive regularization and its background correction

Convolve all base quantities with the SAME nonnegative compact smooth
kernel in (t,x), inside a smaller physical-time strip. This commutes
with (RAD1.1)--(RAD1.2). If positive Gaussian convolution is already
legitimate globally, no added background is needed. Alternatively use
RTE's equal static background zeta rho(x) in both densities, assigning
it zero physical flux. The numerator age equation then has source

    [lambda0_epsilon+zeta rho-n]/delta,                 (RAD2.1)

where n=n_delta,epsilon+zeta rho and m=m_epsilon+zeta rho. The term
zeta rho is required because partial_delta n has no background
derivative whereas the term -n/delta contains that background.

If lambda0<=A0 m before smoothing and A>=max(1,A0), the corrected
incoming source lambda0_tilde=lambda0_epsilon+zeta rho obeys
`lambda0_tilde<=A m`. The total physical source remains the original
nonnegative lambda_epsilon. All formulas below use these corrected
regularized quantities, or a positive convolution with no background.

## RAD3. Exact truncated-entropy damping

For A>=1 define the C1 convex function

    phi_A(r)=r log(r/A)-r+A   if r>A,
             0              if 0<=r<=A.

Put r=n/m, E_A=m phi_A(r), C=K-rJ, and

    F_A=phi_A'(r)K+[phi_A(r)-r phi_A'(r)]J.

The two continuity equations give the exact a.e./distributional identity

    (partial_t+partial_delta)E_A+div_x F_A
      = C.grad phi_A'(r)
        +phi_A'(r)(lambda0_tilde-n)/delta
        +[phi_A(r)-r phi_A'(r)]lambda_epsilon.          (RAD3.1)

The first derivative phi_A' is locally Lipschitz, including at r=A,
so there is no missing interface measure in this chain calculation.
Assume lambda0_tilde<=A m and lambda_epsilon>=0. On {r>A},
phi_A'=log(r/A) and phi_A-r phi_A'=A-r<=0. Moreover

    (r-A)log(r/A)>=r log(r/A)-r+A=phi_A(r),

by `log s<=s-1`. On {r<=A} all entropy terms vanish. Hence

    (partial_t+partial_delta)E_A+div_x F_A
                <= C.grad phi_A'(r)-E_A/delta.          (RAD3.2)

The formerly signed aged-source logarithm has thus become an exact
age-direction derivative and favorable damping. Integrating retains
both age and physical-time traces, and the spatial cutoff flux F_A.

## RAD4. The weighted zero-age boundary is paid

Suppose the joint physical-time/base masses of m and n_delta are
bounded by M and L respectively, uniformly in delta. The actual
normalized cohorts have this property on their admitted finite horizon;
a fixed background on a compact physical strip adds only a fixed
finite mass. For 0<delta<1, the preserved cap n_delta<=m/delta gives

    int E_A <= L log(1/delta)+A M.

Consequently `delta E_A ->0` in joint physical-time/base L1 as
delta decreases to zero. This is a genuine distributional age-boundary
trace, not a claim about the unweighted entropy. Multiplying (RAD3.2)
by delta and differentiating that factor yields

    (partial_t+partial_delta)(delta E_A)
       +div_x(delta F_A)
                    <=delta C.grad phi_A'(r).          (RAD4.1)

The favorable damping has canceled the derivative of delta. The zero
age trace in this WEIGHTED equation is paid by the displayed mass/cap
estimate. Extending an integrated identity to delta=0 still requires
commutator integrability and control of the physical-time and spatial
boundaries. This refinement was supplied and independently reconstructed
by the parent after the first age-direction calculation.

In the global finite-second-moment monokinetic setting of RCV, using
the same heat variance `a=eta delta` in both densities adds the negative
relative-Fisher term. The weighted Young payment leaves the debit

    (1/(2 eta)) m Var_pi(b)(1-delta r) 1_(r>A),          (RAD4.2)

along with the heat spatial boundary term. This removes the explicit
inverse-age factor from that debit, but retains the observation blur,
the finite-second-moment premise and the other boundary terms. No
zero-blur limit of (RAD4.1)--(RAD4.2) is asserted.

## RAD5. What has not been paid

The covariance/transport term remains
`(K-rJ).grad phi_A'(r)`. Even in a globally monokinetic subsystem it
does not vanish after smoothing; RCV gives its conditional-variance
debit. A source bound relative to the current base is necessary for
RAD3's damping, and a restriction to a singular carrier must first
retain its own continuity equations. These are substantive premises.

Allowing heat variance to increase along the age direction can add a
negative relative-Fisher term, but it leaves an observation blur and
the variance cost described in RCV. Neither a shrinking blur nor the
formal damping inequality identifies the UNWEIGHTED unblurred entropy
trace at delta=0. RUD already excludes removing that blur using only separate
base-measure entropy facts. Therefore (RAD3.2) simplifies the source
side of the exact remaining renormalization problem; it does not solve
that problem or the unrestricted Holder target.
