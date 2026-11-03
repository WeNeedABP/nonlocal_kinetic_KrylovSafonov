# Holder regularity for solutions reflected about a spatially Lipschitz velocity center

Date: 3 November 2026. Author: /root.
Status: complete proper-class theorem; independent reconstruction found no gap.
Abbreviation: RCG. The unrestricted target remains unresolved.

The reflection identity is imposed on the SOLUTION. No reflection identity,
regularity, or small oscillation is imposed on its original kernel. The
time derivative of the reflection center is not bounded in the estimate.

## RCG1. Precise statement

Retain the exact original domain, bounded classical solution f, increment-even
stable row, and source h. Put sigma=2s, q=1+sigma, M=||f||_infinity and
H=||h||_infinity, with their original full-velocity and essential-source
meanings. Suppose there is a C1 map

    b:[0,1] x B_1 -> R^d,
    |b(t,x)|<=1/8,           ||D_x b(t,x)||<=L<infinity,

such that

    f(t,x,b(t,x)+w)=f(t,x,b(t,x)-w)                 (RCG1)

whenever both physical velocities are in B_1. In particular the identity
holds on the uniform relative-velocity ball |w|<7/8. Derivatives at the
time ends may be interpreted through a C1 neighborhood or one-sided
traces; all proof contacts occur in the time interior and then extend
by continuity. There is NO bound on b_t, or on derivatives of D_x b.

There are beta in (0,min(1,sigma)/4] and a structural C<infinity such that

    ||f||_(C^(beta/q)((1/2,1) x B_(1/2) x B_(1/2)))
                        <=C(1+L)^(beta/sigma)(M+H).       (RCG2)

The exponent beta and C depend only on d,sigma,lambda,Lambda and the
displayed fixed margins. The displayed power records all dependence on L. In
particular a center b=b(t) has L=0, so neither the estimate nor its
exponent depends on the center's time speed.

This is a proper class: a general solution need not admit RCG1 with a
center obeying the stated bounds. Nothing here obtains such a center
from the original hypotheses.

## RCG2. Localize the true exterior before evaluating reflected sources

Define the centered profile

    G(t,x,w)=f(t,x,b(t,x)+w).

It is centrally even in w on |w|<7/8. Take a fixed radial smooth chi,
equal to one on B_(13/16), supported in B_(7/8), and set

    Ghat=chi(w)G(t,x,w),

extended by zero to every relative velocity. The support stays in the
original physical velocity region because |b|<=1/8. The extension is
bounded by M and centrally even globally.

At relative source velocities |w|<3/4, truncate the TRUE original marks
at |j|<1/16 first. All these receivers are within the relative ball
B_(13/16), where Ghat=G and the original f is locally classical. The
discarded true tail costs at most C Lambda M. The retained inner
extremal inequalities and the material derivative are continuous, so
their a.e. versions extend to every such actual source. Restore the
bounded Ghat tail, at another fixed C Lambda M cost. Consequently,

    M^- Ghat-H_* <= (Tf)(t,x,b+w)
                                  <=M^+ Ghat+H_*,       (RCG3)
    H_*=H+C Lambda M,

with the original increment-even extremal interval. The collision mark
in relative velocity is still j; this is a translation, not a change
of its scale. The true far exterior has never been assumed continuous.

## RCG3. Exact reflected transport identity

Write A=D_x b, using the convention (A w)_i=sum_j partial_(x_j)b_i w_j,
and a=b_t+A b. The chain rule at a fixed relative velocity gives

    Tf(t,x,b+w)
       =G_t+(b+w).D_xG-[a+A w].D_wG.                (RCG4)

The derivatives G_t and D_xG are EVEN in w; D_wG is ODD. Evaluating
RCG4 at w and -w and taking their arithmetic mean yields exactly

    (1/2)[Tf(t,x,b+w)+Tf(t,x,b-w)]
                   =(partial_t+b.D_x)G-(A w).D_wG.  (RCG5)

Both terms containing a cancel, including all of b_t. The w.D_xG
term cancels as well. The term (A w).D_wG is even and is RETAINED.
This remaining velocity-linear drift must not be dropped.

Since Ghat is centrally even and the stable extremal class is invariant
under j -> -j, its extremal values at w and -w agree. Averaging the
upper and lower inequalities in RCG3 separately therefore proves

    M^-Ghat-H_* <= (partial_t+b.D_x)G-(A w).D_wG
                                      <=M^+Ghat+H_*       (RCG6)

on the stated relative source ball. No coefficient from one reflected
source has been identified with the coefficient at the other. Only
their common extremal interval and the actual solution identity are used.

## RCG4. Follow the center flow, then remove the retained linear drift

Fix a final time t in [1/4,1] and a final position x in B_(3/4). Put

    E_*=51/50,
    H_0=min(1/16, log(E_*)/(1+L)).                    (RCG7)

On [t-H_0,t], solve the ordinary characteristic

    x_s'=b(s,x_s),             x_t=x.

Existence and uniqueness on this strip follow from the C1 center and
its spatial Lipschitz bound. The path stays in B_(3/4+H_0/8), hence
strictly in the original position domain. This buffer uses only |b|,
not b_t. Write A_s=D_xb(s,x_s) and let P_s solve the matrix equation

    P_s'=-A_s P_s,             P_t=Id.              (RCG8)

It is invertible and, by the ordinary matrix Gronwall bounds,

    ||P_s||, ||P_s^(-1)|| <=exp(L H_0)<=E_* .        (RCG9)

No commutation of A_s at different times is assumed. Define

    U(s,y)=Ghat(s,x_s,P_s y).

At sources where chi(P_s y)=1, the chain rule and RCG8 give

    U_s=(partial_t+b.D_x)G-(A_s P_s y).D_wG.        (RCG10)

Thus the entire left side of RCG6 is an ORDINARY time derivative.
The possible time/space dependence of P is not differentiated in a
spatial transport term: that term was already canceled before fixing
the characteristic. Each chosen x_s is treated as one passive parameter.

Under the velocity mark change j=P_s z, a row between lambda nu and
Lambda nu becomes an even row between

    lambda_* |z|^(-d-sigma),  Lambda_* |z|^(-d-sigma),
    lambda_*=lambda E_*^(-(2d+sigma)),
    Lambda_*=Lambda E_*^(2d+sigma).                 (RCG11)

To distinguish the normalized amplitude from the full density, write an
original relative row as a_s(w,j)|j|^(-d-sigma), with
lambda<=a_s<=Lambda. Its transformed full density is exactly
a_s(P_s y,P_s z)|det P_s| |P_s z|^(-d-sigma).
The determinant is between E_*^(-d) and E_*^d and the norm distortion
is at most E_*. These explicit bounds are deliberately conservative.
Increment evenness is preserved by the linear change. The transformed
admissible rows form a subclass of the larger stable interval in RCG11;
enlarging to that full interval preserves the two sandwich inequalities.

For |y|<47/64 one has |P_s y|<=E_*47/64<3/4, so this proves on the
FIXED cylinder [t-H_0,t] x B_(47/64)

    M^-_*U-H_* <= U_s <= M^+_*U+H_* .               (RCG12)

U is globally bounded by M in velocity and is classical on the local
source region. Its exterior after the cutoff is an actual bounded
function, not a postulated density or a modified source-law trace.

## RCG5. Obtain a uniform velocity modulus on the required physical patch

Apply the ordinary parabolic proof VRH2--4 to RCG12, with ambient source
ball B_(47/64) and output ball B_(23/32). The fixed margin is m=1/64.
For the quantitative L dependence take

    r=min(m/8,(H_0/2)^(1/sigma)).

For a pair in B_(23/32) at distance less than r, center a spatial ball
of radius 4r at its midpoint. This ball stays strictly in B_(47/64).
Rescale velocity by r and time by r^sigma, using the final backward
strip of length r^sigma<=H_0/2. The full exterior remains bounded by M,
the stable constants remain lambda_*,Lambda_*, and the rescaled source
is bounded by r^sigma H_*. The ordinary estimate on this fixed cylinder
therefore gives a velocity Holder constant

    C(M+r^sigma H_*) r^(-beta).

For a pair at distance at least r the bound 2M pays the same estimate.
Since beta<sigma and H_0 is comparable, up to fixed constants, to
(1+L)^(-1), we obtain

    [U(t,.)]_(C^beta(B_(23/32)))
                  <=C[(1+L)^(beta/sigma) M+H].       (RCG12a)

In the fixed rescaled cylinder the common-reset power estimate chooses
beta using only d,sigma,lambda_*,Lambda_*. Its negative drift on the
bounded pre-exit gap range pays E tau<=C |y-y'|^beta. Ambient exit, the
fixed backward time face and the rescaled source are all paid by this
same estimate. Thus the chosen exponent is independent of H_0. The omitted small marks are
sent to zero on this fixed classical U before the gap cutoff is removed.
Its individual derivatives, including possibly large b_t contributions,
enter only that vanishing fixed-test error, not the final estimate.

At the final time P_t=Id. If v,v' are in B_(9/16), their relative
velocities w=v-b(t,x), w'=v'-b(t,x) are in B_(11/16), strictly inside
B_(23/32). Their relative difference is exactly v-v'. We conclude

    |f(t,x,v)-f(t,x,v')|
        <=C[(1+L)^(beta/sigma)M+H]|v-v'|^beta,        (RCG13)

uniformly for t in [1/4,1], x in B_(3/4), v,v' in B_(9/16).
Decrease beta if necessary so beta<=min(1,sigma)/4. The constants remain
independent of b_t, any modulus of D_xb, and individual derivatives of f.

## RCG6. Return to the original equation for joint regularity

Use the inherited velocity-to-joint interpolation VM25, or its audited
deterministic-envelope proof VSI, on the ACTUAL original equation.
The velocity premise now holds on B_(9/16), with target B_(1/2).
The fixed margin 1/16 is sufficient: in the single-well proof take the
well-center displacement and optimizing radius smaller than 1/64,
and restrict all compared velocities to B_(9/16). All full tails and
source inequalities are localized in the unchanged original domain.
The spatial and time buffers in VSI can be kept as stated.

The interpolation constant is linear in the input velocity Holder bound,
M and H. It yields spatial exponent beta/(1+sigma), characteristic
time exponent beta/sigma, and full Euclidean exponent beta/(1+sigma)
on the target inner cylinder. Adding the bounded sup norm proves RCG2.
The temporal conclusion is obtained from the ORIGINAL kinetic equation.
It does not compose an ordinary time modulus with a rapidly moving
velocity center, which would introduce an unbounded b_t factor.

The reflection center is allowed to vary with x. Its spatial derivative
produces the retained linear drift in RCG5; RCG8 pays this drift with
bounded matrix distortion on a short structural strip. This is the
precise role of the additional spatial Lipschitz premise.

## RCG7. Dependencies and limitations

- VRH2--4: counter_coordinate_reflection_holder.md,
  f2a66a35848715c473ec6dbdd1126d4cbf7a92a5; the complete finite-cutoff
  ordinary parabolic proof, independently reconstructed by root.
- VSI/CIR: counter_velocity_to_spatial_holder.md,
  4369b44379c4f9cd1d0c30fc3977f2fce97babfa; independent root audit in
  root_audit_reflection_and_velocity_interpolation.md.
- Inherited VM25: velocity_modulus_interpolation_20261025.md,
  5ac0e9e16884740a83678312b98953d597b4e08d, read completely. Its general
  conditional interpolation scope predates this window.

The new step is the exact reflection-center graph identity, its bounded
linear-drift removal, and the resulting uniform velocity premise for this
proper class. No original-law receiving-energy bound has been upgraded
to such a uniform premise in the unrestricted problem. No assertion is
made for an arbitrary measurable center or an unbounded spatial derivative.
