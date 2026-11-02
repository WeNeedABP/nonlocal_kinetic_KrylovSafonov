# Compact entropy traces along the full threshold current

Date: 2026-11-02. Author: /root/rank_source.
Status: new exact auxiliary identity; the source-conditioned normal
restriction remains open.

## TEC1. Scope and notation

Use TNC's actual scalar bounded-jump H6 whole-graph scope, with finite
first position moment. All row ratios and 0<sigma<2 are allowed.
Let c_eta=C_eta composed with z be PPA's compact-entropy potential,
which is locally Lipschitz for eta in C_c^2(R). Let G_eta be its
cumulative actual generator source. The pressure-pair measure lambda_y
has base sigma<=1 and no diagonal velocity mass. It is the symmetric
FULL ordered-pair law; restricting it to v<v' would require a factor
two in a symmetric pair integral. For the negative hinge
eta_c(v)=(c-v)_+, let

    F_c=partial_c K_c,
    T^-=(F_c,-S), S=J a_c>=0,
    K_1=(delta,beta), T^+=(K_1-F_c,S).

Both T^- and T^+ are locally L1 normal currents after compact cutoff;
their full joint divergences vanish. All pair integrals below are
symmetric after exchanging the endpoint labels.

The exact compact-entropy identity is

    grad c_eta dot F_c
      =G_eta J 1_(u<c)
       +integral [eta(v)1_(v'<c)-eta(v')1_(v<c)]/(v'-v)
                                                        dlambda_y. (TEC1)

It holds almost everywhere jointly in (y,c), with an ordinary L1
right side on compact sets. It is not a pairing of a Borel derivative
with a singular current: TNC has already paid the full current as L1,
and c_eta is genuinely Lipschitz.

## TEC2. Derive the identity from two entropy potentials

First take eta compact smooth and zeta smooth Lipschitz with at most
linear growth and bounded actual generator. At physical Gaussian
observation scale e, write b_eta,e=E[eta(V)|observed rank], and use
PPA's actual sources G_eta,e, old chart Jacobian J_e and pair lift
lambda_e. Direct differentiation of the two cumulative potentials
gives

    Jac(c_eta,e,c_zeta,e)
       =J_e(G_eta,e b_zeta,e-b_eta,e G_zeta,e)
          +integral Omega_(eta,zeta)(v,v') dlambda_e,

    Omega_(eta,zeta)
       =[eta(v)zeta(v')-eta(v')zeta(v)]/(v'-v).      (TEC2)

The factor in TEC2 follows by expanding two independent copies of
the ONE observed posterior; it is not a product of unrelated
conditional expectations.

For fixed tests, the potentials converge locally uniformly, and PPA
pays their W1,2 bounds. In fact c_eta,e has a uniform local Lipschitz
bound because eta is compact. Write the Jacobian in divergence form
using the uniformly convergent first potential and the weak gradient
of the second. This passes the Jacobian distribution to the ordinary
Sobolev Jacobian. The source terms pass on the ordinary Jdy region
by the same conditional observation/source convergence used in PPA:
b_eta,e tends to eta(u), and G_eta,e tends in the required time/mass
norm. This step does not evaluate a source on collapsed chart mass.

Because eta is compact, Omega_(eta,zeta) is bounded when zeta is a
fixed hinge approximation; for nearby endpoints use the two bounded
slopes, and when one endpoint lies outside eta's support use the
separation in the denominator. WCP's small-gap removal and its
label-preserving pair limit therefore give

    Jac(c_eta,c_zeta)
       =J(G_eta zeta(u)-eta(u)G_zeta)
                           +integral Omega_(eta,zeta) dlambda. (TEC3)

MEC writes K_zeta=rotgrad c_zeta-G_zeta rotgrad t, with
rotgrad f=(f_b,-f_a), and Jac(t,c_eta)=eta(u)J. Hence TEC3 is
equivalently

    grad c_eta dot K_zeta
       =G_eta zeta(u)J+integral Omega_(eta,zeta) dlambda. (TEC4)

The potentially delicate G_zeta term has canceled before a hinge
limit is taken.

Now approximate (c-v)_+ smoothly, preserving a uniform Lipschitz
bound and an O(epsilon) uniform value error. For each fixed epsilon
its generator is bounded, so TEC4 applies. Its right side passes
in L1 locally jointly in (y,c), by the compact-eta bound just noted
and TNC's ordinary/pair integrability. K_zeta tends in the same L1
sense to K_c. Since grad c_eta is bounded, the left side passes as
well. No uniform pointwise bound for the unsmoothed hinge generator
at v=c is needed.

Finally differentiate this identity in c. The derivative of K_c is
the already proved L1 field F_c. For ordered v<v', the derivative
of Omega is

    0                         if c<v,
    -eta(v')/(v'-v)            if v<c<v',
    -[eta(v')-eta(v)]/(v'-v)   if c>v'.             (TEC5)

On a compact c interval the middle term has integral at most
||eta||_infinity for each pair, and the last term is bounded by
Lip(eta). Thus the derivative has an ordinary joint L1 bound.
This proves TEC1 without an inverse-gap assumption.

For eta=1, the same formula recovers grad m dot F_c=-M_c. For
eta(v)=v, justified by the available moment localization, it recovers
grad A dot F_c=-B_c. These check the signs against TNC's original
coordinate identities.

## TEC3. Legitimate traces on normal-current curves

Use a local normal-current decomposition of T^- after a compact
cutoff. On interior curve portions where the cutoff is constant,
the tangent is a positive multiple of T^-. Every locally Lipschitz
function c_eta(y) therefore has an absolutely continuous trace
along almost every such curve, with derivative given by TEC1 times
that same positive normalization. This follows from the ordinary
Lipschitz chain rule and the fact that the current's mass is absolutely
continuous in (y,c); exceptional Lebesgue differentiation sets are
not sampled by the current mass.

TNC gives, in the same sense,

    dt(T^-)=J 1_(u<c)>=0,
    dm(T^-)=-M_c<=0, dc(T^-)=-S<=0,

    dt(T^+)=J 1_(u>c)>=0,
    dm(T^+)=M_c>=0, dc(T^+)=S>=0.                  (TEC6)

Strict versus non-strict threshold inequalities are immaterial
jointly in c. Thus physical time is nondecreasing for both currents;
mass rank and threshold decrease for T^- and increase for T^+.
If physical time is constant on a whole curve interval, the physical
position is constant there too, since its derivative is u times the
time derivative. Injectivity of the actual G then makes y and m
constant on that interval. This does not eliminate singular rank
variation on a set of parameters where dt=0 but which contains no
interval.

## TEC4. The exact lower-velocity leakage term

Fix k and a compact eta supported in (-infinity,k], and consider
thresholds c>=k. The middle term of TEC5 vanishes because its upper
endpoint is above c and hence outside eta's support. Therefore

    grad c_eta dot F_c
       =G_eta J 1_(u<c)
         -integral_(max(v,v')<c) secant_eta(v,v') dlambda_y. (TEC7)

At ordinary inactive points J>0,u>c, PPA's actual one-endpoint anchor
says that every pressure pair has an endpoint equal to u. Such a
pair cannot have BOTH endpoints below c. The source/ordinary term
also vanishes, so

    grad c_eta dot F_c=0 on {J>0,u>c}, c>=k.        (TEC8)

This is an exact constraint from the entropy primitives, stronger
than merely saying that their traces are AC. On collapsed pressure
J=0, however, TEC7 retains the explicit term formed by pairs whose
two velocities are below threshold. It need not vanish by the
ordinary anchor, which has no assertion on that region.

There is a symmetric statement for T^+ and compact entropies
supported above the threshold. It follows by subtracting TEC1 from
grad c_eta dot K_1=G_eta J-ell_eta.

## TEC5. Source-sensitive use and the precise remaining bridge

Take a genuine downward annular source with incoming u_0 above a
chosen threshold c and post-source velocity below c, with fixed
separation from c. USP's universal weighted partner trace identifies
the complete initial pair as (u_0+w,u_0), after division by the actual
rank displacement |R_(tau+h)-R_tau|. Consequently the early actual
source-pair mass with BOTH endpoints below c is negligible at that
scale, in source-Palm probability, for every allowed row ratio and
0<sigma<2. On the finite-density positive-q source cohorts of USP6,
the scale is h and the conclusion holds in every finite Palm Lr.
UPT strengthens the positive-q conclusion to the unweighted count
in its retained proper CIE class. No unweighted critical-slope trace
or critical quotient uniform integrability is asserted.

This is aligned with the only leakage left in TEC7. It is not yet
a proof that the relevant portion of a Smirnov curve is the actual
source-conditioned pair cohort. The full TNC current is normal, but
an arbitrary restriction by recent-source history or by the ordinary
below-graph set need not be normal. TSL provides a tagged signed
current in its proper class; it does not automatically make that
current a positive subcurrent of TNC with the same curve decomposition.

Accordingly TEC8 does not by itself exclude infinitely flat departure
from an ordinary below-graph source point. The concrete next obligation
is to couple the actual source cohort to a normal positive current,
or otherwise control precisely the lower--lower pair term in TEC7
along the relevant source-driven curve. A generic fixed-cone locality
argument remains ruled out by CCV, and a scalar common-Minty chain
rule remains ruled out by CMS.

## Supporting arguments

- PPA's actual pair lift, Sobolev entropy identities and PPA14.
- MEC's current formulas and source cancellation.
- TNC's L1 threshold derivative, positivity and physical projection.
- WCP for label-preserving pressure and small-gap removal.
- USP and AES for the universal weighted incoming source partner
  trace; UPT for the distinct proper-CIE unweighted refinement.
