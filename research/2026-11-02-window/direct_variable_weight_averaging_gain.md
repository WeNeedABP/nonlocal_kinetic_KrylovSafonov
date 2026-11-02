# The kinetic integrability gain permits a fully variable bounded weight

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: proved analytic lemma, independent audit requested. This enlarges
RWS's LINEAR gain and compactness interface, not yet its evolution or
Holder theorem. No unproved dynamic-weight energy chain rule is used.

## VWG1. Statement

Let 0<s<1 and T=partial_t+v.grad_x. Suppose

 0<b0<=omega(t,x,v)<=b1<infinity,
 f in L2_(t,x)H^s_v,
 T(omega f)=F in L2_(t,x)H^{-s}_v.                   (VWG1.1)

There is a p_*>2 and a structural C such that

 ||f||_Lp_* <=C[||f||_(L2Hs)+||F||_(L2H^{-s})].      (VWG1.2)

The weight may be completely measurable in ALL variables. In particular
T omega need not exist as a bounded function for this estimate. The
proof never differentiates the denominator of a weighted average.
Transport with the opposite sign has the identical conclusion.

Write

 alpha=1/[2(1+s)], N=2d+1, M=d+2,
 q=2N/(N-2alpha)>2,
 p_w=2+2s(q-2)/(2s+Mq)>2.

Any fixed p_* strictly between 2 and p_w is admissible. These exponents
are deliberately nonoptimal.

## VWG2. Two norms for the weighted reconstruction

First localize to a fixed velocity ball. Put g=omega f and

 E=||f||_(L2Hs)+||F||_(L2H^{-s}).

For a nonnegative smooth approximate identity psi_delta in velocity,
0<delta<=1, define

 N_delta f=psi_delta *_v g,
 b_delta=psi_delta *_v omega,
 R_delta f=N_delta f/b_delta.

The denominator lies in [b0,b1] pointwise, even though it can be rough
in t,x. Weighted Jensen, followed by the fractional translation bound
on f, gives

              ||f-R_delta f||_2<=C delta^s E.      (VWG2.1)

Indeed, for each t,x,v the difference is a weighted average of
f(t,x,v)-f(t,x,w). The normalized weight is bounded by
(b1/b0)psi_delta(v-w). Integration therefore gives the ordinary
fractional translation estimate. No derivative of omega occurs.

The frequency proof in RWS2 applies to Tg=F without any regularity
of g in velocity. Applied to the translated test psi_delta(v-.), and
integrated in output velocity, it gives

 ||N_delta f||_(L2_v H^alpha_(t,x))<=C delta^(-M) E.

Ordinary velocity convolution also gives

 ||N_delta f||_(L2_(t,x)H^alpha_v)
                   <=C delta^(-alpha)||g||_2
                   <=C delta^(-M)E.

Both norms are for the NUMERATOR. Together they bound its full
isotropic H^alpha norm in all N variables. Sobolev embedding thus
implies

 ||N_delta f||_Lq<=C delta^(-M)E,
 ||R_delta f||_Lq<=C delta^(-M)E.                   (VWG2.2)

The second inequality uses only b_delta>=b0. No H^alpha regularity
of R_delta f or of 1/b_delta is asserted.

## VWG3. Approximation gives a genuine gain over L2

Normalize E=1. For lambda>=1, Chebyshev and VWG2 give

 |{|f|>2lambda}|
   <=C lambda^(-2)delta^(2s)
          +C lambda^(-q)delta^(-Mq).

Choose

 delta=lambda^(-(q-2)/(2s+Mq)).

The two exponents agree and are -p_w. Thus f has a uniform weak-L^p_w
bound at levels lambda>=1. At levels below one its L2 norm gives
the bound C lambda^(-2). Integrating the distribution function against
lambda^(p_*-1), with 2<p_*<p_w, is finite at BOTH endpoints. This proves
(VWG1.2) in the velocity-localized case.

This step is why a completely rough denominator causes no loss of the
positive integrability gain: it is never differentiated. The stronger
space-time Sobolev assertion for f in RWS3 does use a weight independent
of t,x and is not being extended here.

## VWG4. Global velocity localization

Use the fixed unit-cell partition and each cell's constant-center
Galilean coordinates from RWS4. For f_i=chi_i f and g_i=omega f_i,

 T g_i=chi_i F.

The transformed weight remains between b0 and b1, irrespective of its
t,x dependence. The square-summed H^s and H^{-s} localization estimates
are the same as RWS8. The local Lp_* conclusions are invariant under
each cell's Galilean shear, and bounded overlap with p_*>2 gives

 ||f||_Lp_*^p_* <=C sum_i E_i^p_*
                     <=C (sum_i E_i^2)^(p_*/2).

This proves the global statement. All variables in the Galilean shift
use the fixed cell center, not the variable velocity.

## VWG5. A compactness supplement with a paid transport derivative of the weight

The integrability gain alone does NOT imply compactness of f when
omega varies. For example, a bounded rapidly oscillating time weight
can make omega f fixed while f oscillates. A useful sufficient extra
premise for a sequence is

 T omega_n bounded locally in L2_(t,x)H^{-s}_v.      (VWG5.1)

Assume in addition the uniform local energy/source bounds of VWG1.
For a fixed finite smooth velocity partition phi_l at scale eta,
form

 a_(n,l)=integral omega_n f_n phi_l dv,
 b_(n,l)=integral omega_n phi_l dv.

Velocity averaging makes BOTH families compact in local L2_(t,x).
For b_(n,l), localize omega_n in t,x,v before applying the averaging
lemma; its boundedness pays the cutoff terms, and (VWG5.1) pays the
transport source. Denominators stay between two positive structural
multiples of eta^d.

After extraction, a_(n,l) and b_(n,l) converge strongly in L2 and almost
everywhere. Their quotient converges strongly in L2: separate the
numerator difference using the lower bound, and use dominated
convergence on the fixed limiting numerator times the bounded
reciprocal difference. Hence the finite weighted reconstruction is
compact. Its error is C eta^s times the velocity energy, by the same
weighted Poincare calculation as WRP5. Let eta decrease to zero.
Thus f_n is strongly compact in local L2 of all variables.

In particular, a uniform bound |T omega_n|<=M omega_n supplies
(VWG5.1). This is an ACTUAL additional transport budget; boundedness
of omega_n alone does not supply it.

## VWG6. What this does and does not pay for a dynamic reversible weight

If an actual kernel admits a bounded positive weight omega(t,x,v)
with J=omega K symmetric, and if T omega is a bounded function, the
formal weighted equation is

 T(omega f)=L_J f+(T omega)f+omega h.                (VWG6.1)

Were the corresponding weighted energy construction available, VWG1
would give its linear gain and VWG5 would give density compactness
under a uniform transport budget for omega. These analytic pieces no
longer require the weight to be frozen in t,x.

However, RWE4's simple mollification proof cannot be imported verbatim:
time-space mollification no longer commutes with multiplication by
omega. A dynamic weighted energy/renormalization identity, the actual
law construction, and its forward/adjoint bounds must still be proved
at the proposed weight regularity. Nor do the target's arbitrary rows
supply a symmetrizing dynamic weight or its transport budget. This
note proves only the displayed analytic lemmas and identifies those
remaining premises explicitly.
