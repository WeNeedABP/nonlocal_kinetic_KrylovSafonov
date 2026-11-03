# A product observer has a paid full vertical logarithmic budget

Date: 2026-11-02. Author: `/root/copy_current`.
Status: complete auxiliary interface; independent audit requested.
This is a matched PRODUCT observer, not the triangular SSD3 copy.
The full physical spatial transport term is retained. No favorable
sign for that transport or for total information production is claimed.

## PVB1. Use the fixed-channel logarithmic source budget

Fix B,c>0, and use FCT with independent stable reference coordinates

    O_h=(Y,Z)=(X_t+N_(B h^sigma), V_t+N_c).

The velocity marginal q_c is even and at most C_c nu, so FCT removes
one fixed channel J=eta q_c and defines the actual residual law Q.
It retains the original sharp field with its explicitly paid O(alpha)
source and row K^res=K-J. Neither the channel nor Q varies with h.

Write r_alpha(t,h)=E_Q Var(I|O_h). FCT6 gives

    integral_(h_min)^H integral_0^T r_alpha(t,h)dt dh/h<=C_c,
    h_min>=exp(-1/alpha),   H<=exp(-S_0),             (PVB1)

for every included sharp-window interval. The constants may depend on
fixed c,B,T and the structural parameters. The same estimate holds
for the unnormalized genuinely alive population before any velocity
exit: its Bayes risk is at most the ordinary Q risk by the trial-
estimator argument. No conditioning of the physical row on survival
is performed.

For an actual compact limit Q for which FCT14 applies, the full product
risk has a finite integral over 0<h<=H, and hence

    lim_(H downarrow 0) integral_0^H integral_0^T
                                      r_limit(t,h)dt dh/h=0.   (PVB2)

One may first form this actual limit and then genuinely kill it at a
fixed velocity radius R. The risk domination gives PVB2 for that alive
law too. This avoids assuming continuity of a killing functional in
the earlier compactness passage. PVB1 alone is not uniform tail
tightness in alpha; PVB2 is a statement about one fixed limit.

## PVB2. The entire vertical row response is linear in the risk

At any frozen finite hidden measure, let b(y,z)=E[I|Y=y,Z=z], p the
joint output density, and r=integral p b(1-b). The hidden row j_H is
arbitrary, increment-even, and at most Lambda nu. It affects only the
hidden velocity, so its response can be moved onto the independent
velocity noise:

    s_H(n)=L_(j_H) p_c(n)/p_c(n),
    |s_H|<=C Lambda/c,
    E[s_H(N_c)|H,N_(B h^sigma)]=0.                  (PVB3)

The bound is exactly ISR1's isotropic stable response score. It holds
for every hidden row without averaging coefficients or assuming any
regularity of them. The entire information response is consequently

    T_j=E[s_H(N_c)(2I b-b^2)]
       =-E[s_H(N_c)(I-b)^2],
    |T_j|<=C Lambda r/c.                            (PVB4)

The zero term subtracted is I, since I is binary and fixed in the
hidden state. Its conditional score mean is zero. This simple linear
risk estimate keeps ALL physical marks. It does not require bounded
hidden velocity or a phase density.

For the constant unit stable velocity generator, variation of c gives
the exact information dissipation identity

    -partial_c E=D_v,
    D_v=integral p(y,z) integral
           |b(y,z+w)-b(y,z)|^2 nu(dw)dy dz>=0.

Applying PVB4 to that constant row proves

                         D_v<=C r/c.               (PVB5)

These are full-observation quantities. No projected spatial energy
has been substituted for D_v.

## PVB3. The genuinely paid critical vertical integrals

Combine PVB1 with the pointwise PVB4--5. For the actual full pre-exit
row K^res, including increments that cause a genuine velocity exit,

    integral_(h_min)^H integral_0^T
            [D_v(t,h)+|T_(K^res)(t,h)|]dt dh/h<=C_c. (PVB6)

At a fixed actual compact limit, both integrals have vanishing H tails
by PVB2. The same is true for its fixed-radius alive population.
The response is the entire hidden-row information response, not just
its coefficient-covariance part or its positive part.

For a killed law this frozen response uses the FULL pre-exit row. Its
actual evolution equation separately removes the genuine post-exit
receivers. PVB6 does not silently restrict marks to stay in the ball.
Nor does it claim that an exit measure weighted by dh/h is paid: such
a weighting would multiply its mass by a logarithmic interval length
and requires a separate estimate. The ordinary dh rectangle uses the
finite exit bound in PVB4 below.

## PVB4. Retain the full spatial transport and genuine faces

For the actual population alive while |V|<=R, the frozen physical
transport response also has a simple independent-noise score:

    s_tr=-V dot grad p_(B h^sigma)(N_(B h^sigma))
                                      /p_(B h^sigma)(N_(B h^sigma)),
    |s_tr|<=C_B R/h,
    E[s_tr|H,N_c]=0.

The same subtraction of I gives

    T_tr=-E[s_tr(I-b)^2],
    |T_tr|<=C_B R r/h.                              (PVB7)

It follows from PVB1 that the ABSOLUTE microscopic spatial transport
current is integrable in dt dh for this product observer. Its small-H
tail tends to zero in the fixed-limit setting PVB2. The assertion is
not a favorable sign and is not an estimate without the fixed true
velocity localization.

At fixed hidden measure, spatial-noise differentiation is monotone:

    -partial_h E=sigma B h^(sigma-1) D_x,
    D_x=integral p(y,z) integral
           |b(y+u,z)-b(y,z)|^2 nu(du)dy dz,
    D_x<=C r/(B h^sigma).                          (PVB8)

The last estimate is the same isotropic score argument in the spatial
coordinate. Consequently the positive spatial-noise-removal production
is integrable in dt dh under PVB1 and has a vanishing tail under PVB2.

The exact directed information balance, with D0=partial_t-partial_h,
is

    D0 E=T_tr+T_(K^res)+sigma B h^(sigma-1)D_x
                                              -dE_exit.       (PVB9)

At an exit atom, dE_exit is the integral of the removed-receiver
information perspective 2I b-b^2 over the actual removal segment.
It is signed, and its absolute value is at most the removed mass.
The continuous exit part has the same bound. Thus integrating it
against ordinary dh over 0<h<H costs at most H Q(tau_R<=T).
All physical time and h faces of PVB9 are retained when it is integrated.
The usual positive-horizon convolution and bounded perspective chain
rule justify this identity on every h strip away from zero; PVB6--8
pay its microscopic bulk limit, and the displayed bound pays its actual
ordinary-rectangle exit term.

The term sigma B h^(sigma-1)D_x is nonnegative and can create
information. The transport term is signed. Their absolute integrability
does not turn PVB9 into a contracting balance, exclude a moving spatial
label, or prove the unrestricted Holder estimate. The completed
interface is a full vertical critical budget and a full spatial-current
integrability statement for one explicit matched observer, with its
real source law, true exits and genuine faces.

Inputs: FCT6 at `e9240dbe4cbc5eade82ad788474baa19c93cfbb6`; ISR1's
isotropic score at `3657e4cd5157a508cff5c0d28e8197c9131e856d`; MRP/TCR's
already retained source interface as specified in FCT1--3.

## Provenance and scope reconciliation

FCT7 records the exact inherited SCL/LDB/LDN/BDC/BSD sources recovered
after this derivation. Fixed-cutoff limiting spatial Dini uncertainty
and finite binary commutators were already established there. Thus
PVB's fixed-cutoff limiting conclusions are useful explicit product-
observer interfaces, not the first Dini or finite-current theorem in
the repository. The direct score formulas PVB4--5 also show exactly
which FULL vertical quantities are paid for this particular observer.

The uniform prelimit input used here is FCT's unweighted SAME-receiver
budget for the full macro observation; PVB2--3 do not require velocity
killing for their vertical conclusions. The bounded-velocity condition
enters the spatial transport estimate PVB7. None of these scope
distinctions supplies the missing macroscopic sign or communication
argument, and no triangular-copy energy is identified with this product
observer's energy.
