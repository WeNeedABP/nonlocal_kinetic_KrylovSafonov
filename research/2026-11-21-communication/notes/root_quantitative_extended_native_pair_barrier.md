# EGB36 — The full quantitative native barrier survives the envelope limit

21 November 2026 UTC. Author: `/root`.
**Auxiliary bridge candidate, version 2; independent audit requested.**
Version 1 is preserved under `../versions/` with suffix `4a20ccf2`.
The unrestricted target remains open.

EHT35 proves disjointness of the two extended finite-height sets by
selecting bounded contacts. Its complete contact probability gives a
stronger quantitative conclusion. Passing the truncated receiving heights
before increasing the curvature, then applying Jensen, preserves the
original logarithmic pair barrier. Under NCE36's actual own-height trace,
this is a barrier on the two actual original particle laws and their
common-velocity receiving channels. No phase density or contact/path
identification is required.

## 1. Exact inherited hypotheses and notation

Read EHT35 completely at Git blob
`503304cdeba4d06b37e77bf1321ab7586672034a`, especially E15--E21 and
the one-sided representative in Sections 3--4. Read NCE36 v2 at
`c1b91533e5a557be125893483830a52a3f6c9c31`, especially N1--N7 and
Sections 6--8. The latter identifies the own-height trace and actual
dominated receiving trace on one compatible native sequence.

Use EHT's common original exponential obstacles, with epsilon_n down
to zero, and transported positive quadratic matrix Qbar(t). At every
fixed curvature c in its cofinal countable family, write

    h_i,n^c=(1-U_i,n^c)/epsilon_n,
    mathcal H_i(t,z)=sup_c h_i^c(t,z).                    (E1)

The source height in the exponential obstacle is F_i,n>=0, with obstacle
`exp(-epsilon_n F_i,n/2)`. Use precisely the common-majorant/native
convention of EHT and NCE; the actual contact regions agree with these
original fields. All contacts below are original legal contacts.

At a good convergence time, EHT gives `h_i,n^c(t,z)->h_i^c(t,z)`. The
exact global original native pair premise is EHT E18:

    F_0,n(t,a)+F_1,n(t,b) >= b_n(d_0(a,b)),
    b_n(q)=[2 exp(-c_bar epsilon_n)-1-q^(epsilon_n)]_+
                                                    /epsilon_n. (E2)

We use the same-time kinetic distance

    d_0((x,v),(x',v'))=|v-v'|+|x-x'|^(1/(1+sigma)),     (E3)

or the repository's equivalent max convention with its fixed comparison
constant retained in c_bar. For the sum convention E3, no comparison
constant is needed below. The proof only uses the triangle inequality,
continuity, and its displayed Euclidean power bound. If the native pair
premise is declared on only a restricted carrier, the conclusion has
exactly that scope; this note does not extend a local E2 by fiat.

Define the extended nonnegative function

    b(q)=(-2c_bar-log q)_+, q>0,       b(0)=+infinity.   (E4)

The claim is

    2[mathcal H_0(t,z_0)+mathcal H_1(t,z_1)]
                      >= b(d_0(z_0,z_1))              (E5)

at every interior time in the specified EHT representative. An infinite
left side is read in the extended sense. In particular this recovers
EHT's disjointness at z_0=z_1, while giving a quantitative separation
at distinct points.

## 2. Keep the entire contact law at fixed curvature

Fix a good common convergence time t, a curvature c, and two centres
z_i. Let mu_i,n be an attaining barycentric contact law from EHT E15
(an o(1) near-attaining law in the NORMALIZED h objective, equivalently
an o(epsilon_n) error in the raw U objective, gives the same limits). Let
A_i,n denote its random contact, and put

    Y_i,n=F_i,n(t,A_i,n),
    phi_n(y)=(1-exp(-epsilon_n y/2))/epsilon_n.

The exact deficit identity reads

    E phi_n(Y_i,n)
       +(c/2) E |Qbar(t)^(1/2)(A_i,n-z_i)|^2
                          =h_i,n^c(t,z_i).            (E6)

No upper bound on E Y_i,n is inferred at this finite n. The exponential
deficit saturates at 1/epsilon_n, so that inference would be false.

Nevertheless the joint laws of (A_i,n,Y_i,n) are tight along n. Phase
tightness follows from the quadratic term of E6. For every fixed R>0,

    P(Y_i,n>R)<=h_i,n^c/phi_n(R),
    phi_n(R)->R/2.                                    (E7)

First take a limsup in n and then increase R. Every subsequential
limit therefore has a finite nonnegative height coordinate Y_i.

There is also a full first moment AFTER this limit. Concavity of phi_n
and phi_n(0)=0 imply

    phi_n(y) >= [phi_n(R)/R] min(y,R),       y>=0.

For fixed R, weak convergence and E6 give

    E min(Y_i,R) <=2 h_i^c(t,z_i).

Increase R by monotone convergence. Lower semicontinuity of the squared
phase distance gives simultaneously

    E Y_i<=2h_i^c(t,z_i),
    E|A_i-z_i|^2<=2h_i^c(t,z_i)/(c q_*),              (E8)

where q_*>0 is a lower eigenvalue bound for Qbar on the fixed interior
time neighborhood. This is a moment of the contact-law limit, not
uniform integrability of the untruncated prelimit receiving heights.

## 3. The native pair constraint passes to these two contact laws

Take the two contact laws independently, solely to compare their
original native values at the same time. Extract their weak limits
simultaneously; products of these tight probabilities converge as well.
At every n the pair satisfies E2. Its limiting law satisfies

    Y_0+Y_1 >= b(d_0(A_0,A_1))       almost surely.     (E9)

Here is the required sequential check, including the diagonal. If
q_n->q>0, then b_n(q_n)->b(q), by the expansion at fixed finite log q.
If q_n->0, for each fixed delta>0 and all large n,
`b_n(q_n)>=b_n(delta)`. The liminf is at least b(delta); increasing
1/delta proves divergence to infinity. Thus a sequence with bounded
limiting Y_0+Y_1 cannot violate E9, even by approaching coincident
contacts at an epsilon-dependent rate. This proves support in the
closed limiting constraint, for example by a subsequence/Skorokhod
argument on the finite-dimensional contact/height space.

No kinetic path law is assigned to these contact probabilities. They
are used only in this deterministic same-time native comparison.

## 4. Jensen removes the contact spread without losing the coefficient

Suppose `M=mathcal H_0(t,z_0)+mathcal H_1(t,z_1)<infinity`, and write
delta=d_0(z_0,z_1). E8 and the kinetic triangle inequality imply

    E d_0(A_0,A_1)
       <=delta+C[(M/(c q_*))^(1/2)
                     +(M/(c q_*))^(1/(2(1+sigma)))].   (E10)

For example, each first velocity moment is bounded by its second
moment to the power one half, and each position moment of exponent
1/(1+sigma) by its second moment to the power 1/[2(1+sigma)].
Constants in E10 are numerical, depending only on the distance
convention and sigma. No phase density is used.

The function b on (0,infinity) is convex and nonincreasing: it is the
maximum of zero and the convex function -2c_bar-log q. Its extended
value at zero is its lower semicontinuous limit. E8--E9 and Jensen give

    2[h_0^c(t,z_0)+h_1^c(t,z_1)]
       >= E(Y_0+Y_1)
       >= E b(d_0(A_0,A_1))
       >= b(E d_0(A_0,A_1))
       >= b(delta+C[(M/(c q_*))^(1/2)
                    +(M/(c q_*))^(1/(2(1+sigma)))]).   (E11)

In the first line the correct direction is from the upper moment
bound: `2 sum h_i^c >= E sum Y_i`. Every other quantity is
nonnegative, so no undefined signed expectation is introduced.
For delta>0 increase c along EHT's cofinal curvature family. The
right side tends to b(delta), and the left is bounded by 2M. If
delta=0 the right side diverges unless M is infinite. This proves
E5 at every good convergence time.

## 5. Extend to the specified interior-time representative

Fix an arbitrary interior t and suppose both extended heights there
are finite. For each fixed c, EHT's one-sided time representative
allows good times approaching t from its declared side with

    h_i^c(t_n,z_i)->h_i^c(t,z_i).

In ECR time these are good times from the left; in the original
calendar convention they are from the right. This is the ordinary
one-sided trace of `h_i^c+C t`, not an assertion of pointwise
convergence of the original sequence at t.

Repeat E6--E11 at those good times while keeping c fixed. Their
combined h_i^c values are bounded by M+o(1); Qbar has the same
positive lower bound on the time neighborhood. Passing these times
to t gives the right side of E11 with M (or M+arbitrarily small
positive slack). Then increase c. The native constants in E2 are
unchanged. This proves E5 at t, including honest times subsequently
sampled by an actual law. It makes no assertion for arbitrary
modifications of the extended fields on null time sets.

## 6. Consequence for the exact NCE actual particle laws

NCE supplies, on each actual colour law at every interior time,

    mathcal H_i(t,Z_i,t)<=H_i,t/2.                      (E12)

On their independent product, combine E5 and E12 to obtain

    H_0,t+H_1,t >= b(d_0(Z_0,t,Z_1,t))                 (E13)

simultaneously at all interior times on the full-probability trace
event. The extended fields are deterministic common native fields,
so (E5) applies to any pair of their finite own-trace points. It is
not a conditional common-noise contact-law assertion.

NCE's ACTUAL dominated receiving trace similarly gives, for the
same common receiving velocity u and actual original post-heights
Y_i, on any genuine dominated channel,

    Y_0+Y_1 >= b(d_0((X_0,u),(X_1,u)))
       =[-2c_bar-(1/(1+sigma))log|X_0-X_1|]_+.         (E14)

This is an ordinary physical receiving-compensator statement. It does
not create an all-velocity trace at a selected crossing time. Expanded
receiver channels must still lie in the native comparison scope of
E2; when E2 is global and NCE exhausts its original legal compacts,
there is no additional restriction to a single fixed velocity ball.

## 7. Exact use in a late gated pair clock

For h=T-t, restrict to `|X_0-X_1|<=h^kappa`, with kappa>0. On the
additional event `|V_0-V_1|<=h^nu`, 0<nu<1/sigma, E3 and E13 give

    S_t:=H_0,t+H_1,t
       >= min(nu,kappa/(1+sigma)) log(1/h)-C.          (E15)

The common-velocity receiver lower bound E14 is at least one on
this spatial gate for all sufficiently small h. These are the
quantitative native premises needed by PMR36 and the native-gated
small-tail clock. They are consequences of the exact native envelope
and original-law trace chain, rather than new density assumptions.

E15 alone does not control the gated clock's normalized observer
mass or its large-relative-velocity loss. The paired-current and
copy-payment obligations remain open. This note supplies the native
barrier bridge only.

## Provenance

- EHT35: `research/2026-11-20-duality-contact/notes/original_scaled_envelope_height_compactness.md`,
  `503304cdeba4d06b37e77bf1321ab7586672034a`.
- NCE36 v2: `current_native_complete_feature_exhaustion_and_receiving_trace.md`,
  `c1b91533e5a557be125893483830a52a3f6c9c31`; matching review
  `a8841f4b9ae61bd4d5d2ddca9c75d2ae484b3c9f`.
- PMR36: `particle_pair_height_midpoint_receiver_source.md`,
  `696e3cf6b250f9253415e7c236845b269fcbb450`, for the prospective
  pair-source application, not as an input to E5.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
