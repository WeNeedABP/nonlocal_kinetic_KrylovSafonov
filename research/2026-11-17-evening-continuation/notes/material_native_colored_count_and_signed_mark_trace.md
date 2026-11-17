# Native near-bit fidelity improves counted and signed-mark traces

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **NCT28**, version 1.
Status: complete auxiliary estimates and an exact scope calibration;
independent audit requested. No communication theorem is claimed.

The generic MAT28 count loss c^(-1/2) improves to sqrt(epsilon/c) when
the count is tested against a bounded live field close to its immutable
initial bit. There is also a uniform signed-mark estimate with arbitrary
bounded predictable SOURCE coefficients, including measurable normal
fields. An ENDPOINT spatial test has an additional current even when the
native error is identically zero; it cannot be discarded.

## 1. One actual law and its native error

Use MAT28's unchanged full kinetic law on [0,H], with even row in a fixed
stable interval, and its genuine selected lower channel on
A_r={r<|w|<2r}. Its marked intensity is

    a_r pi_r(dw)dt=lambda 1_(A_r)(w)nu(dw)dt,
    a_r=c_(d,sigma)lambda r^(-sigma).

The initial bit I belongs to the initial sigma field. Fix c>=1 and
h=c/a_r<=H. All selected jumps and their FULL actual future remain.
No phase-only restart kernel or independent replacement trajectory is
introduced. Write Pi for the actual MAT28 event/age coupling:

    int G dPi=(1/c) E sum_(S<=H) int_0^(min(h,H-S))
          G(S,Z_(S-),w_S,S+u,Z_(S+u),I)du.             (NCT1)

Let F_t be any [0,1]-valued adapted live field for which the source value
F_(S-) is predictable; a CPB stopped clipped semimartingale is one
example. Set

    e_t=E|F_t-I|,         epsilon=int_0^H e_t dt.        (NCT2)

Cadlag fields have identical ordinary-time errors with left limits. A
bounded Borel spatial decoder G(t,X_t) is also predictable because X is
continuous, and the statements below apply directly whenever its native
error NCT2 is known. There is no inference here that a new decoder has
small error merely because F does.

## 2. Counted native fidelity, without a semimartingale estimate

Let N_t be the number of selected events in ((t-h)_+,t]. It has mean
m_t=a_r min(t,h)<=c and variance m_t. Since |F_t-I|<=1,

    E[N_t |F_t-I|]/c
       <=e_t+sqrt(e_t/c).                             (NCT3)

Indeed subtract m_t from N_t and use Cauchy--Schwarz and
E|F_t-I|^2<=e_t. Reversing event/age order in NCT1 therefore gives

    int |F_end-I|dPi<=epsilon+sqrt(H epsilon/c).

The pre-source marginal is w_h(s)ds Law(Z_s), with 0<=w_h<=1, so

    int |F_pre-I|dPi<=epsilon,
    int |F_end-F_pre|dPi
                       <=2epsilon+sqrt(H epsilon/c). (NCT4)

These statements include the initial interval t<h and the terminal age
truncation. They require neither an extra h strip debit nor a uniform
Lusin approximation. The field and law may vary with r or alpha, because
the displayed native error is retained quantitatively.

For CPB's fixed classical stage, after the fixed-alpha j limit,
epsilon<=C_H alpha. Thus NCT4 is a genuine rate for that varying native
field, unlike MAT28's qualitative fixed-Borel trace. It is not a rate
for all bounded Borel functions on the occupation.

## 3. Centered signed marks and arbitrary predictable source tests

Let a_s(w) be a predictable marked integrand satisfying, almost surely,

    |a_s(w)|<=A,
    int a_s(w)pi_r(dw)=0.                             (NCT5)

It may depend on the whole pre-event history and the initial bit. For
example, for any bounded predictable unit vector n_s,

    a_s(w)=n_s dot w/(2r)

satisfies NCT5 with A=1. Multiplication by any bounded predictable
scalar source test is also allowed, with its supremum norm in A. The
coefficient can be a bounded Borel normal field evaluated at the source;
no derivative or modulus of that normal field is used.

For any deterministic measurable age weight kappa(t,s) with
|kappa|<=1, put

    Q_t=int_((t-h)_+,t] kappa(t,s)a_s(w) N^r(ds,dw).

For each FIXED t this is a martingale stochastic integral on its time
interval: the compensator vanishes by NCT5. Isometry gives

    E Q_t^2<=A^2 c,
    E[Q_t I]=0.                                      (NCT6)

The second identity follows from the martingale property and the fact
that I is initial. No independence from future residual jumps is used.
Consequently

    |(1/c)int_0^H E[Q_t F_t]dt|
                 <=A sqrt(H epsilon/c).               (NCT7)

Equivalently, in the exact event/age coupling,

    |int kappa(t_end,s_source)a_source(w)F_end dPi|
                 <=A sqrt(H epsilon/c).               (NCT8)

This holds uniformly over every predictable source integrand satisfying
NCT5. The corresponding integral with F_pre is exactly zero by
compensation, so F_end in NCT8 can be replaced by F_end-F_pre.

The same proof works with any bounded initial variable B in place of I
provided E|F_t-B|^2 is used in epsilon. For NCT2 the initial bit and the
[0,1] range give the particularly simple L1 error. Native bracket or
drift estimates can supply the error, but are not needed once it is
known.

## 4. A polynomial diagonal can beat the generic count barrier

If epsilon<=C alpha, choose

    r=alpha^b, c=alpha^(-a), h comparable to alpha^(b sigma-a),

where a,b>0. Then h->0 if a<b sigma. The signed bound NCT8 divided by r
tends to zero if

    b<(1+a)/2.                                       (NCT9)

The unsigned bound NCT4 divided by r additionally requires b<1.
These conditions have solutions for every 0<sigma<2. For instance
choose any sufficiently small b>0 and a=b sigma/2. This is a real
improvement over a generic native-error-free count estimate c^(-1/2)/r,
whose vanishing would require a>2b and contradict a<b sigma.

The conclusion is exactly the scaled native trace NCT4 or signed
response NCT8. It does not supply EBD28's uniform Lipschitz Taylor
criterion, a velocity normal trace for an arbitrary singular carrier,
or the geometric conversion of signed response into communication.

## 5. The endpoint multiplier that does not cancel

For an arbitrary bounded endpoint test phi_t=phi(t,Z_t), NCT6 only gives

    (1/c)E[Q_t F_t phi_t]
      =(1/c)E[Q_t I phi_t]
        +(1/c)E[Q_t(F_t-I)phi_t].                     (NCT10)

The last term is bounded by A||phi||_infinity sqrt(e_t/c). The first
term need not vanish, since phi_t is not measurable before the recent
interval. A source multiplier can be incorporated in NCT5 and preserves
the cancellation; an endpoint multiplier cannot be silently moved there.

Here is an exact calibration on the original full stable class. Take
d=1, q identically lambda, V_0=X_0=0, and F=I identically 1. Thus
epsilon=0. Let a_s(w)=w/(2r), and let phi_t=sin(xi X_t), xi>0. For t>=h,
the Poisson exponential formula for this additive kinetic stable law
gives

    (1/c)E[Q_t sin(xi X_t)]
      =exp[-Phi_t(xi)](1/h)int_0^h int
            (w/(2r))sin(xi u w)pi_r(dw)du,             (NCT11)

where

    Phi_t(xi)=lambda int_0^t int
                   [1-cos(xi(t-s)w)]nu(dw)ds.

All stable marks, including the complement of A_r, remain in Phi_t.
NCT11 is also obtained by the Poisson add-one formula for the selected
annular component, which is independent of the residual additive
component in this constant-row example. It does not assert such an
independence for a general state-dependent row.

Let m_2=int(w/r)^2 pi_r(dw), a positive constant independent of r.
As rh->0, expansion of sine on the bounded selected annulus gives

    (1/c)E[Q_t sin(xi X_t)]
      =exp[-Phi_t(xi)] [xi m_2 r h/4+O_xi(r^3 h^3)].   (NCT12)

In particular, after division by rh the endpoint current tends to a
strictly positive number, despite zero native error. This is not a
counterexample to communication or to the target: it is a calibration
of the extra endpoint-test term in NCT10. It shows why an attempted
gradient/normal derivation must retain the actual kinematic current.

## 6. Exact remaining use-point

NCT8 allows source normal fields or other bounded source tests without
losing the small native error. What remains is a valid same-law identity
that turns this signed response of F_end into the desired spatial
derivative or cross-color communication. A Taylor expansion of a
classical F_j at a scale selected from its derivative norm is not uniform
in the required fixed-alpha j limit. A spatial smoothing of F_j is not
automatically near the original bit at a polynomial scale. Likewise,
NCT10's endpoint term must be evaluated or canceled by an actual current
identity, rather than estimated by the native fidelity alone.

Sources used in full:

* MAT28 v2, `material_matched_annular_descendant_borel_trace.md`,
  blob `5ead463de47b3f9f38b014dc4ed4f5be2684eadc`.
* CPB v2, `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
* EBD28 v2, `material_endpoint_bundle_and_uniform_taylor_defect.md`,
  blob `425147c733c55feb5a38f357770b60d8e8755560`, for the distinct generic
  normal-trace criterion and its count scaling obstruction.

The proof is elementary compensated-mark martingale calculus on the
unchanged actual law; no external regularity theorem is invoked.
