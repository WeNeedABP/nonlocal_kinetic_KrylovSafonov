# Regular moving conditional hyperplanes cannot carry projected singular mass

Date: 2026-10-27. Author: `/root/final_geometry`.
Status: complete proper-class candidate; independent reconstruction requested.
The normal/center regularity assumed below is not proved for PSH's general
measurable conditional hyperplane. No unrestricted target conclusion follows.

Inputs read in full: `terminal_velocity_barrier.md`, frozen
`46ebd30b42b974c06cb65a1b933ec09c62d2e3bf` (TVB), and
`terminal_nonlinear_graph_bound.md`, frozen
`fcf2fc5957e6124e56b687d773763916b551e28f` (TNG). The last-window freezing
argument is TNG's mechanism. This note extends it from full velocity graphs
to spatially varying affine VELOCITY HYPERPLANES in every dimension, then
connects it explicitly to PSH/PWI's conditional moment matrix.

## RHE1. Local hyperplane-tube estimate

Let (X,V) be an actual conservative kinetic semimartingale, X'=V, with
predictable even velocity jump density between lambda|w|^(-d-sigma) and
Lambda|w|^(-d-sigma), zero symmetric-truncation drift and no continuous
velocity martingale. Fix 0<tau<T<=1 and B>=1. Let n(t,x) be a deterministic
Borel unit vector and c(t,x) a deterministic Borel real function. Assume
for every t and x,y in B_(B+1),

    |n(t,x)-n(t,y)|+|c(t,x)-c(t,y)|<=H|x-y|^eta,
    1/(1+sigma)<eta<=1.                                 (RHE1.1)

No time continuity, derivative, variation bound, or absolute bound on c
is imposed. Denote by a in (0,1/2] the structural terminal-slab exponent
in TVB2. Set

    b=sigma(a+1/eta)/(1+sigma+a),
    zeta=sigma a(1+sigma-1/eta)/(1+sigma+a)>0.              (RHE1.2)

Then, uniformly for tau<=t<=T and 0<r<=1,

    P(|X_t|<=B, |V_t|<=B,
                    |n(t,X_t).V_t-c(t,X_t)|<r)<=C r^zeta. (RHE1.3)

The constant depends only on d,sigma,lambda,Lambda,tau,B,H,eta. Initial
phase points or laws are arbitrary. The same upper bound holds with an
additional event of survival through t, hence after integration for any
stopped occupation. It remains valid after adding any FIXED finite-rate
receiving resets with deterministic total rate q, with C additionally
depending on q. No uniformity as q tends to infinity is asserted.

## RHE2. Conditional last-window proof

Fix t>=tau and 0<delta<=tau. Condition on the history at s=t-delta, and put

    x_c=X_s+delta V_s,       Delta X=X_t-x_c.

The stable upper-bound maximal estimate gives, conditionally on that
history,

    P(|Delta X|>R | F_s)<=C min(1,delta^(1+sigma)R^(-sigma)). (RHE2.1)

Indeed |Delta X| is at most delta times the maximal velocity excursion;
split actual velocity jumps at R/(2delta), use their bounded compensator
for the large part and the small-jump square-martingale inequality for the
rest. Evenness cancels every symmetric annular drift. This calculation,
and TVB's bounded smooth terminal test, apply to the stated predictable
actual characteristics; no finite-cutoff approximation or Markov property
is needed in this use of the inherited arguments.

When x_c is in B_(B+1), freeze e=n(t,x_c) and a_c=c(t,x_c). These are
fixed under the conditioning, e is a unit vector, and TVB2 yields

    P(|e.V_t-a_c|<2r | F_s)
                    <=C min(1,r^(sigma a)delta^(-a)).    (RHE2.2)

Outside B_(B+1), choose arbitrary fixed default values for e,a_c. On the
target event |X_t|<=B and |Delta X|<=1, that default case cannot occur.

Put H_*=(B+1)H. On |V_t|<=B, (RHE1.1) gives

    |n(t,X_t).V_t-c(t,X_t) - [e.V_t-a_c]|
                                          <=H_*|Delta X|^eta.

For H_*>0 choose R=(r/H_*)^(1/eta), first restricting r so that R<=1.
The target event together with |Delta X|<=R is therefore contained in
the frozen terminal slab in (RHE2.2). Averaging the conditional estimates
gives

    P(target)<=C r^(sigma a)delta^(-a)
                       +C H_*^(sigma/eta)delta^(1+sigma)r^(-sigma/eta).
                                                               (RHE2.3)

If H=0, both n and c are constant in x on the relevant ball; the same
argument uses any R<=1 and the simpler resulting bound. One may also
enlarge H to max(H,1) at the start, which covers that case uniformly.

For fixed finite receiving-reset rate q, remove resets only on this last
window using the exact bounded no-reset likelihood. The no-reset sublaw
is exp(-qdelta) times an actual law with only the original K-component;
its predictable stable bounds remain the same. The probability of any
reset in the window is at most qdelta. Thus the right side of (RHE2.3)
only gains qdelta. This argument does not condition the future K evolution
to be independent of reset marks or clocks.

For sufficiently small r take delta=r^b, with b from (RHE1.2). Both powers
in (RHE2.3) then equal zeta. Also zeta<=b: indeed

    zeta/b=a(1+sigma-1/eta)/(a+1/eta)<=a sigma/(a+1)<1,

using eta<=1, sigma<2 and a<=1/2. Hence qdelta<=q r^zeta for r<=1.
The constraints delta<=tau and R<=1 are handled at larger r by the
trivial probability bound one, changing only the displayed constants.
This proves (RHE1.3). Reflection handles X'=-V with unchanged bounds.

## RHE3. Consequence for the singular hyperplane from PSH

Let mu be a projected occupation as in PSH, and let pi_(t,x) be its
conditional velocity law. PSH proves that mu_s, its spacetime-Lebesgue
singular part, is carried by points where pi_(t,x) is supported in some
affine velocity hyperplane. The normal and center supplied by PSH are
only measurable.

Suppose a portion E of mu_s instead admits deterministic representatives
n,c satisfying (RHE1.1), with

    pi_(t,x){v:n(t,x).v=c(t,x)}=1 for mu_s-almost every point of E.

Then mu_s(E)=0. To verify it, first restrict to tau<=t<=T, |x|<=B,
and receiving velocities |v|<=B. Let r decrease to zero in (RHE1.3),
integrate in t, and use monotone convergence of the tube events. The
occupation of that exact phase constraint is zero. Let integer B increase
and positive rational tau decrease. A countable union covers the whole
finite interior horizon. The same argument permits a countable collection
of local regular normal/center representatives, each with its own finite
H and exponent strictly above the kinetic threshold.

Thus any projected singular component that survives PSH must escape EVERY
such countable regular-hyperplane cover. This is a proper geometric
restriction, not a proof that the general conditional normal has the
required regularity.

## RHE4. A quantitative covariance-tail criterion in the stopped geometry

Here is a direct conditional application to PWI's stopped |V|<=B setting.
Restrict the observation to one FIXED region tau<=t<=T, |x|<=B, with
tau>0 as in RHE1. Let C_v(t,x) be the ordinary conditional covariance of
V under a family of stopped occupations mu on this region. Their total
masses are bounded by T<=1. The structural characteristic bounds and any
added finite reset rates are uniform, so the PWI divergence bound D for
the COMPLETE stopped occupation is uniform as well. Apply PWI to that
complete measure and only then restrict its estimate to the observation
region; no unproved normal trace for a spatially restricted current is
needed. No uniform version of the displayed power is asserted
as tau decreases to zero; qualitative interior conclusions can instead
use countable exhaustion.
Fix 0<kappa<1 and E_kappa={det C_v<kappa}. Assume there are deterministic
unit fields n_kappa and centers c_kappa, satisfying the SAME spatial
Holder exponent eta and constant H on the observation region, such that
on E_kappa

    c_kappa=E_pi[n_kappa.V],
    E_pi|n_kappa.V-c_kappa|^2<=kappa^(1/d).                 (RHE4.1)

For instance these could be regular choices of minimum-eigenvalue normal
and conditional mean, but their regularity is an EXTRA assumption.
Chebyshev's inequality conditionally on (t,x), followed by RHE1, gives

    mu(E_kappa)<=C r^zeta+kappa^(1/d)r^(-2) mu(E_kappa)
                <=C r^zeta+T kappa^(1/d)r^(-2).           (RHE4.2)

Taking r=kappa^(1/[d(zeta+2)]) proves the structural tail bound

    mu(E_kappa)<=C kappa^delta_0,
    delta_0=zeta/[d(zeta+2)]>0.                           (RHE4.3)

PWI4a replaces its Gaussian-weighted determinant by det C_v on this fixed
stopped velocity box. PWI5 therefore supplies uniform projected
integrability with a power modulus of exponent

    delta_0 / [(d+1)delta_0+1].                           (RHE4.4)

This conclusion concerns a family with uniform normal/center regularity,
fixed geometry, and the required determinant-direction selection. The
target ellipticity assumptions alone do not supply any of those added
regularity bounds. RHE isolates a sufficient estimate for the new PWI
criterion and does not replace its remaining hypothesis by a theorem.
