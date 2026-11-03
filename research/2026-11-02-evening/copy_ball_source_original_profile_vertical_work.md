# Original-profile work on the exact ball-source vertical connector

Date: 3 November 2026. Author: `/root/copy_current`, with the sharp
chart-invariant norm and continuous-profile scope specified by `/root`.
Status: exact source component; independent audit requested.

This is a companion to BVT6 and BSA. It bounds the vertical work of
the ORIGINAL continuous profile, not just the work of a fixed compact
entropy. The estimate uses the actual source POSTvalue and no base
derivative, no threshold derivative of U, and no regularity of a
forward base chart. It does not pay horizontal profile work.

## BVW1. Exact source measures and the two kernel bounds

Retain BVT's actual finite uniform-ball channel, selected slab and
genuine source stopping time. Put

    Gamma_B(dw)=(2B)^(-1)1_(|w|<B)dw,       B>0.

For immutable label i in {0,1}, let beta_i^pre(dt,dx,du) be the
actual pre-source measure and let beta_i^post be its receiving
measure with the SAME physical base (t,x), obtained by adding the
independent Gamma_B mark to u. No old marginal or chosen graph is
substituted for this source law. Write

    epsilon_i=int |U(t,x,v)-i| d beta_i^post(t,x,v).          (BVW1)

GSL/GSC supplies epsilon_i=O(alpha) for the unforced sharp family;
with a bounded source term, its already paid compensated-martingale
error must be included in epsilon_i. The argument below is stated
in terms of the actual quantity (BVW1).

For the physical hinge h_r(u)=(r-u)_+, the even channel has zero
physical first moment. Direct integration gives its positive flux

    E_r(u)=L_Gamma h_r(u)=(B-|r-u|)_+^2/(4B).              (BVW2)

The derivative exists away from r=u and equals the receiving CDF
difference everywhere in the weak sense:

    partial_r E_r(u)=Gamma_B{u+w<r}-1_(u<r),
    |partial_r E_r(u)|=(B-|r-u|)_+/(2B).                 (BVW3)

There is no atom in this first derivative: E is continuous. In
particular, pointwise almost everywhere in r,

    E_r(u)<= (B^2/2) Gamma_B(r-u),
    |partial_r E_r(u)|<=B Gamma_B(r-u).                 (BVW4)

The endpoints |r-u|=B are irrelevant to all the displayed measures.
The sharper constants are useful only for transparency; BVT's
larger receiver constant was already sufficient.

Set

    dV_i(t,x,r)=int E_r(u) beta_i^pre(dt,dx,du) dr,
    dD_i(t,x,r)=int partial_r E_r(u) beta_i^pre(dt,dx,du) dr.

Then D_i=partial_r V_i distributionally. Both are finite on the
full source measure: int E_r dr=B^2/6 and
int |partial_r E_r|dr=B/2. The unsigned derivative after integration
in u is bounded by the integral of the unsigned kernel derivative.
Therefore (BVW4) yields the TWO genuine receiver bounds

    int |U(t,x,r)-i| dV_i <= (B^2/2) epsilon_i,
    int |U(t,x,r)-i| d|D_i| <= B epsilon_i.              (BVW5)

The second estimate controls the current's actual threshold
boundary variation by the same original-U receiving error. It is
not an arbitrary boundary trace inferred from a bulk estimate.

## BVW2. Work is a distribution for a continuous original profile

Orient the pure vertical current as V_i e_r. Define its ORIGINAL-U
work intrinsically by

    W_i=div_r(U V_i e_r)-U D_i.                         (BVW6)

For every compact test phi, continuous in the physical base and C1
in r with bounded phi and partial_r phi, this means

    <W_i,phi>=-int U partial_r phi dV_i-int U phi dD_i.

Both terms are meaningful: (BVW5), the constant label and finite
source masses give their absolute integrability. Since
int partial_r phi dV_i+int phi dD_i=0, subtracting the constant i
and applying (BVW5) proves

    |<W_i,phi>|
      <=epsilon_i[(B^2/2)||partial_r phi||_infinity
                                      +B||phi||_infinity]. (BVW7)

For classical U, (BVW6) is literally `(partial_r U)V_i` as a
distribution. For the continuous original MRP profile, (BVW6)
remains a distribution of order at most one in the threshold, with
the displayed negative-Lipschitz norm bound. It is NOT asserted to
be a finite Radon measure or to have total variation O(epsilon_i).
The receiver error alone does not control variation of U in r.
Reversing the orientation changes the work's sign and leaves the
estimate unchanged.

## BVW3. True restrictions, source weights and chart pushes

Any nonnegative bounded predictable departure weight b(t,x,u)
independent of r can be incorporated into beta_i^pre. Its receiving
measure is the correspondingly marked actual post-source measure.
If 0<=b<=1, the right side of (BVW7) is dominated by the original
epsilon_i. This includes the exact positive extra-source submeasure
in GSC/BSA, and an actual pre-source alive flag. Genuine post-death
faces of the complete phase current remain separate. No arbitrary
restriction in r is made silently: a threshold cutoff chi changes
the derivative to chi D_i+chi' V_i, which is explicitly paid by
applying (BVW7) to chi phi.

Let S be ANY specified measurable map of the physical base (t,x)
to a base observation y. Retain the physical base as a source mark,
and push V_i, D_i and their U-weighted versions with

    (t,x,r) -> (S(t,x),r).

For a test phi(y,r), the pullback has exactly

    partial_r[phi(S(t,x),r)]=(partial_r phi)(S(t,x),r).

Consequently (BVW7) holds with the SAME constants after this push.
No derivative of S, no Lipschitz forward-chart bound and no physical
base derivative of U enter. This statement applies uniformly to
every member of a common-observation base-chart approximation,
provided the original physical-base mark is retained. If an actual
inverse-base identification G has separately been established, the
same marked value can then be written U(G(y),r). Such an inverse is
not needed to prove the bound.

Replacing the marked physical-base value of U by a different
observation-base value requires its own continuity/localization
passage. It is not part of the measurable-push assertion. Likewise
the work of a whole current contains horizontal terms not tested
by (BVW7).

## BVW4. Exact scope and provenance

The inputs are BVT6's actual ball source and physical hinge, GSL/GSC's
original stopping-time POSTvalue budget, and BSA's exact positive
extra-source domination. The previously audited BVT source is
`copy_ball_source_vertical_receiver_trace.md`, Git blob
`165ac2d32d5796e0dd9274425c32ac2bfe47112b`; BSA is
`copy_ball_source_absorption_and_work.md`, Git blob
`b47f539048c5fb593d1be778efe4120a487fa8d0`.

What is additionally paid here is the receiver error of the vertical
BOUNDARY measure and hence the variable original-U vertical work
in a norm preserved by every same-observation base push. Compact
base entropy potentials have identically zero work on this vertical
addition, as BSA proved; the original U need not be base-only, so
(BVW7) is a distinct, quantitative statement.

Neither this bound nor source absorption supplies a favorable sign
for the complete horizontal-plus-vertical profile work. The surviving
horizontal original-U component, true threshold/time faces, and the
spatial communication/overlap requirement are still obligations.

## BVW5. A uniform normalized connector for growing source balls

The following normalization was suggested and independently
reconstructed by `/root/entropy_gate`. It is useful when B changes
with the sharp family, as in BSS/SOT. Put z=r/B and let q_B denote
the map that keeps the physical base and sends r to z. Define the
NORMALIZED vertical current geometrically by

    Vbar_i e_z=(1/B) (q_B)_#(V_i e_r).                    (BVW8)

The derivative of q_B on the vertical direction is 1/B. Hence the
coefficient measure of Vbar_i is `(1/B^2)(q_B)_# V_i`, while its
divergence is `(1/B)(q_B)_# D_i`. For a unit actual source law,

    mass(Vbar_i)=1/6,       |div Vbar_i|(all)<=1/2.       (BVW9)

These statements retain an additional bounded departure weight by
domination. Write U_B(t,x,z)=U(t,x,Bz), with the same physical-base
mark as before. The corresponding distributional work is exactly

    Wbar_i=(1/B)(q_B)_# W_i.

Apply (BVW7) to the pullback phi(t,x,r/B), whose threshold derivative
is `(1/B) partial_z phi`, and divide the result by B. This gives

    |<Wbar_i,phi>|
       <=epsilon_i[(1/2)||partial_z phi||_infinity
                                      +||phi||_infinity]. (BVW10)

Thus its mass, boundary variation and original-U vertical work norm
have constants independent of the ball size. The same-base-map
invariance of BVW3 is unchanged. In BSS's balanced growing-ball
choice, the actual receiving error is O(sqrt(Delta)), so the
normalized work has that rate as well.

Normalization changes the threshold scale and current magnitude;
it is not identification with an unnormalized original-threshold
current. In particular it gives no convergence of the scaled
original profiles, no uniform horizontal work bound, and no
spatial-overlap lower bound.
