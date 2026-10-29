# Velocity-resolved entropy anomalies of a whole Borel kinetic graph

Date: 2026-10-28. Author: `/root/source_geometry`.
Status: written auxiliary theorem, awaiting independent reconstruction.
This refines QSA's scalar anomaly using every smooth velocity entropy. It
does not exclude the hypothetical graph or resolve the unrestricted target.

## VRA1. Actual law and notation

Work in velocity dimension one on an open physical-time interval J. Let
X'=V, with V a cadlag square-integrable martingale, no continuous
martingale part, and predictable even jump density K_t(w) satisfying

    lambda |w|^(-1-sigma) 1_(|w|<=R)
        <= K_t(w) <= Lambda |w|^(-1-sigma) 1_(|w|<=R),
    0<sigma<2, 0<R<infinity.

Assume finite integrated third velocity moments on compact time intervals;
bounded initial velocities and bounded jumps provide this. No Markov
property, phase density, spatial density, or regular coefficient is assumed.
Suppose hypothetically that the WHOLE occupation is a Borel graph:

    V_t=b(t,X_t),  dt times P-almost everywhere.                 (VRA1.1)

Write mu(dt,dx)=dt Law(X_t)(dx). Conditional averaging of K at (t,X_t)
gives an even Borel k(t,x,w) with the same bounds, mu-almost everywhere.
Because V=b on the whole occupation, no velocity argument is lost in this
averaging. This is only a representation of the weak source, not a Markov
projection theorem.

Choose a positive smooth probability kernel phi on R with bounded
logarithmic derivative and finite third moment, and put phi_r(y)=r^-1
phi(y/r). For example a normalized (1+y^2)^(-3) works. At time t define

    p_r(t,y)=E phi_r(y-X_t),
    u_r(t,y)=E[V_t phi_r(y-X_t)]/p_r(t,y),
    pi_r(t,y)=E[(V_t-u_r(t,y))^2 phi_r(y-X_t)].

The density p_r is strictly positive. Throughout, the derivative u_(r,y)
is an ordinary spatial derivative of this smooth observation.

## VRA2. The jump-segment source is diffuse in velocity

For mu-almost every z=(t,x), set b=b(z) and define, for xi!=b,

    m_z(xi)=integral_(|xi-b|)^R
                 (a-|xi-b|) k(z, sign(xi-b)*a) da,             (VRA2.1)

with zero when |xi-b|>=R. Its arbitrary value at xi=b is immaterial.
This is a nonnegative locally integrable density, with

    integral_R m_z(xi) dxi
             = (1/2) integral_(|w|<=R) w^2 k(z,w) dw.           (VRA2.2)

It is strictly positive for 0<|xi-b|<R and is bounded above and below by
the same formula with k replaced by Lambda*a^(-1-sigma) and
lambda*a^(-1-sigma). A possible infinite value at xi=b is integrable:
(VRA2.2) follows directly from Tonelli and sigma<2.

For every smooth eta with compactly supported second derivative,
Taylor's integral remainder and Fubini give exactly

    L_k eta(b)=integral_R eta''(xi) m_z(xi) dxi.                (VRA2.3)

Indeed a jump w contributes the integral of eta''(xi)|b+w-xi| over
the segment joining b and b+w. Thus the source measure

    M(dz,dxi)=mu(dz) m_z(xi) dxi                              (VRA2.4)

has positive mass in velocity intervals away from the graph and satisfies
M{(z,xi):xi=b(z)}=0. The whole-graph occupation measure
nu(dz,dxi)=mu(dz)delta_(b(z))(dxi) instead gives its full mass to that graph.

## VRA3. Exact entropy anomaly before passing to the limit

For a fixed eta as in VRA2, let

    e_r=E[eta(V_t)phi_r(y-X_t)],
    q_r=E[V_t eta(V_t)phi_r(y-X_t)],
    D_(eta,r)=e_r-p_r eta(u_r),
    F_(eta,r)=q_r-p_r u_r eta(u_r)-eta'(u_r)pi_r.

The mass, momentum and eta moment equations give

    (S_eta)*_x phi_r
      = partial_t D_(eta,r)+partial_y F_(eta,r)
                       +eta''(u_r)pi_r partial_y u_r,         (VRA3.1)

where S_eta(dz)=mu(dz) integral eta''(xi)m_z(xi)dxi. The sign and
coefficient can be checked from

    partial_t[p_r eta(u_r)]
      +partial_y[p_r u_r eta(u_r)+eta'(u_r)pi_r]
                       =eta''(u_r)pi_r partial_y u_r.

For eta(v)=v^2 this is precisely QSA's conservative coefficient 2.
The identity does not require eta convex. Smooth entropies with compact
eta'' have at most affine growth, so the actual moment formulas are
justified by the finite velocity moments and bounded jump radius.

Whole monokineticity implies, on every compact time buffer,

    integral E|V_t-u_r(t,X_t+rG)|^3 dt ->0,                    (VRA3.2)

where G has density phi and is independent. This follows by approximating
b(t,X_t) in L3(dt times P) by bounded continuous functions of (t,X_t),
using them as predictors at (t,X_t+rG), and applying conditional Jensen.
The argument does not require a density for X_t. It also gives vanishing
second prediction error.

Taylor's remainder gives |D_(eta,r)|<=C_eta pi_r and

    |F_(eta,r)|
      <= C_eta p_r[|u_r| E(|V-u_r|^2 | t,Y=y)
                            +E(|V-u_r|^3 | t,Y=y)].           (VRA3.3)

Here Y=X+rG. Holder's inequality and the third moment bound show that
D_(eta,r) and F_(eta,r) tend to zero in L1 on compact time buffers,
globally in y. Passing in (VRA3.1) therefore gives, for every smooth
compactly supported spacetime test psi and velocity test q,

    lim_(r->0) integral psi(t,y) q(u_r(t,y))
                               pi_r(t,y) partial_y u_r(t,y) dt dy
          = integral psi(z) q(xi) M(dz,dxi).                  (VRA3.4)

To obtain an arbitrary q in C_c^infinity(R), choose eta with eta''=q.
This is an exact velocity-resolved refinement of the quadratic anomaly.
The signed anomaly is supported at the OBSERVED mean velocity u_r, while
its required source limit is diffuse over actual jump segments.

For fixed r these signed integrals are finite. Quotient differentiation
and the bounded observation score give

    |partial_y u_r| <= C/r E[|V-u_r| | t,Y=y],
    integral pi_r |partial_y u_r| dy
                  <= C/r E|V_t-u_r(t,Y)|^3.                  (VRA3.5)

The last inequality follows by conditional Holder (or monotonicity of
conditional Lp norms). It uses the same cubic quantity as WVP, with no
claim that its r^-1 factor is paid.

## VRA4. A source-forced relative entropy divergence

Choose nonnegative psi in C_c^infinity(J times R) and chi in
C_c^infinity(R) such that

    integral psi(z)chi(xi) M(dz,dxi)>0.                        (VRA4.1)

Such cutoffs exist on every positive-mass interior occupation region.
Define finite measures on (t,y,xi) by

    nu_r = psi(t,y)chi(u_r) p_r dt dy delta_(u_r)(dxi),
    A_r  = psi(t,y)chi(u_r) pi_r |partial_y u_r|
                                           dt dy delta_(u_r)(dxi),
    B_r  = psi(t,y)chi(u_r) pi_r partial_y u_r
                                           dt dy delta_(u_r)(dxi).

Thus |B_r|<=A_r and A_r=f_r nu_r, with

    f_r=(pi_r/p_r)|partial_y u_r|.

For ell(a)=a log a-a+1 (ell(0)=1), one necessarily has

    H_r := integral ell(f_r) dnu_r -> +infinity               (VRA4.2)

as r decreases to zero. Consequently for every fixed p>1,

    integral f_r^p dnu_r -> +infinity.                        (VRA4.3)

Proof. First, (VRA3.2) and the approximate-identity observation imply
weak convergence

    nu_r -> nu_* := psi(z)chi(b(z)) mu(dz)delta_(b(z))(dxi).

For bounded continuous tests, replace u_r by V in the observation with
the vanishing prediction error, then replace X+rG by X. Uniform
continuity on compact sets and finite moments justify the replacements.

Suppose H_r were bounded along a sequence r->0. The variational entropy
inequality, or the elementary superlinear growth of ell, gives bounded
total mass of A_r. Their common compact cutoff support makes them tight.
Take a weakly convergent subsequence A_r->A and B_r->B. Joint lower
semicontinuity of relative entropy implies A<<nu_*. For completeness,
this semicontinuity follows by writing entropy as the supremum over
continuous g of

    integral g dA_r - integral (exp(g)-1) dnu_r.

The domination |B|<=A follows by testing continuous functions and passing
to the limit. Formula (VRA3.4), applied to products of compact tests,
identifies B as the NONZERO nonnegative measure psi(z)chi(xi)M(dz,dxi).
Such products determine finite measures on the compact support. But B is
singular to nu_*: B gives zero mass to xi=b(z), while nu_* is carried
there. This contradicts B<<A<<nu_*. Therefore no bounded-entropy
subsequence exists, proving (VRA4.2). Since a^p controls ell(a) from
above up to a constant and nu_r has uniformly bounded mass, (VRA4.3)
follows by the same subsequence argument.

The argument does not assume a priori bounded total variation for the
signed anomalies: that bound is a consequence of the hypothetical entropy
bound whose failure is proved. Nor does it infer Borel-set convergence
from weak convergence alone; the variational entropy argument supplies
the required absolute-continuity conclusion.

## VRA5. Scope, consistency, and the remaining obligation

QSA forces a nonvanishing scalar anomaly. VRA additionally forces
concentration of its absolute magnitude relative to the observed mass:
uniform relative entropy, uniform relative Lp for any p>1, or a uniform
bound for (pi_r/p_r)|partial_y u_r| would rule out a whole Borel graph.
None of those bounds has been obtained from the stable kernel hypotheses.

This cannot be applied only to the singular part of projected occupation.
Every identity above is for the WHOLE conservative population, exactly as
in QSA and CEV. The LSP all-time label does not itself imply whole
monokineticity. Thus the result is a new necessary source-concentration
condition and an exact sufficient auxiliary criterion, not a Holder proof.

The finite-jump branching law BGD1 provides a consistency check: it is
whole-monokinetic and has a positive source on its waiting atom, so its
entropy anomalies must concentrate at that atom's outgoing interface.
Its loss of noise on the moving population violates the persistent stable
lower bound. VRA alone does not distinguish that model from the stable
case; doing so still needs a bound using repeated positive production.

Sources read: QSA and CEV in research/2026-10-28-window; WVP, BGD and CHX
were additionally fetched at remote main f0facf83758920f6cf2fb3cba366c25200ba59b2.
The new argument uses elementary moment identities, conditional expectation,
Taylor's formula, Holder's inequality, and the displayed entropy variational
formula. No external regularity theorem or formal proof checker is used.
