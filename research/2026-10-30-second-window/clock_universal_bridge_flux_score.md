# A universal incoming-velocity score for actual clock bridges

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: exact single-bridge and conditional-mixture identities, with the
error energy independently checked by `/root/bridge_intrinsic_energy`.
The resulting incoming-posterior current is retained, not bounded away.
No spatial trace or Holder conclusion follows yet.

Inputs: GTC, OBC, and BIE (`bridge_intrinsic_coefficient_energy.md`).
The useful difference from a separate coefficient-gradient estimate is
that the divergence of coefficient times density has a universal linear
part: the arbitrary frozen Gaussian variance cancels from that part.

## UFS1. A pushforward divergence identity

Use BIE notation for a bounded positive endpoint tilt f:

    p_B(u,x)=g_u(x)h(u,x)/h(0,0),
    b=grad log h, H=Hess log h,
    F=x+(1-u)b, J=D F=I+(1-u)H, A=J-I.

The map F is the smooth global diffeomorphism justified in BIE4.
Let p_F be the density of F(u,B_u). For any fixed u<1, the divergence
transformation formula gives

    div_y(J^2 p_F)/p_F
       =J grad_x log p_B+div_x J
       =J(-B/u+b)+Delta F,                                (UFS1)

where the right side is evaluated at `x=F^(-1)(y)`. In the first term
J is symmetric; the formula holds with `J J^T` for a general Jacobian.
For a direct proof, write `p_F(F(x))=p_B(x)/det J(x)` and apply the
Piola identity to the vector with components `J_ik p_B` for each fixed i.
Its x divergence is `sum_k partial_k(J_ik p_B)`; dividing by p_B gives
UFS1. There is no derivative of the measurable terminal f.

Define

    R_u=Jb+Delta F+(F-JB)/u
       =b/u+A b-A B/u+Delta F.                            (UFS2)

Then UFS1 is simply

    div_y(J^2 p_F)/p_F=-F/u+R_u.                          (UFS3)

In particular R=0 for a constant endpoint tilt. The identity concerns
the COMBINED coefficient and density score, before their product is
split by Young's inequality.

## UFS2. The remainder has an entropy-paid integrated square

Fix `eta in (0,1)`. The BIE identities imply

    integral_eta^1 E_Q |R_u|^2du <=C_(eta,d,m/M) Ent,       (UFS4)
    Ent=E_Q log[f(B_1)/h(0,0)].

The terms b/u and A b are bounded by BIE3 because u>=eta and A is
uniformly bounded. Since `Delta F=div J`, its square is bounded by
`d ||grad J||^2` and BIE7 applies. Here is a complete bound for the
remaining term A B/u, which cannot be handled by a pointwise bound on B.
For any smooth scalar function a and the Gaussian g_u, integration by
parts and Young give

    integral x_i^2 a^2 g_u
       <=2u integral a^2 g_u+4u^2 integral |partial_i a|^2g_u.

Apply this to every entry of A. The density p_B is between structural
positive multiples of g_u. Consequently

    E_Q |A B/u|^2
       <=C [u^(-1) E_Q||A||^2+E_Q||grad A||^2].

Integrating on `[eta,1)` and using BIE4 and BIE7 proves UFS4. Smooth
cutoffs justify the Gaussian integration by parts; the finite derivative
energies then remove them. This proof is uniform over every frozen
measurable tilt in the fixed positive bounds. It does not assert a
bound for arbitrary pre-jump-state derivatives of that tilt.

## UFS3. Scaling removes the frozen variance from the linear score

At an actual clock atom of size q let Q be its transported Gaussian
variance, and let v_0 be its actual pre-jump velocity. The bridge velocity
and operational covariance are

    V=v_0+sqrt(Q) F(u,B_u),
    C=(Q/q) J^2.

Let p be the conditional density of V for this frozen component. Scaling
UFS3 gives

    div_v(C p)/p
       =-(v-v_0)/(q u)+e,
    e=(sqrt(Q)/q) R_u.                                    (UFS5)

The coefficient of `v-v_0` is `1/(q u)`, independent of the row-dependent
ratio Q/q. Moreover

    q integral_eta^1 integral |e|^2 p dv du
        <=C (Q/q) Ent <=C_structure,eta.                  (UFS6)

The last comparison is GTC's bound on Q/q. For the actual Gaussian
bridges in PHR/WOR, the tilt is constant and the remainder vanishes
exactly, even when Q/q depends arbitrarily on the frozen spatial state
and the clock band.

## UFS4. Arbitrary actual prior mixtures preserve the identity

Condition on a current clock size q and its physical time, and disintegrate
all pre-jump variables over the ACTUAL position X=x. The initial velocity,
row and Q may have any joint law given X, including own-history dependence.
The current velocity has the conditional density rho_(x,u) from BIE6.
Let Cbar be its posterior operational covariance. Define the displacement
current

    D_(x,u)(v)=integral (v-v_0) p_(omega,u)(v) dpi_x(omega),

where omega denotes all frozen pre-jump variables. Then

    div_v(Cbar rho)= -D/(q u)+E,
    E=integral e_(omega,u) p_(omega,u) dpi_x(omega).        (UFS7)

Conditional Jensen and UFS6 give

    q integral_eta^1 integral dx_mu integral |E|^2/rho dv du
                  <=C_structure,eta.                    (UFS8)

Here `dx_mu` is the position marginal itself; no spatial density has been
introduced. The same statements hold after retaining an immutable initial
label among the variables conditioned on.

The displacement current is globally integrable even without a first
moment for v_0: its absolute integral is bounded by the expected bridge
increment, at most `C sqrt(q)`. Locally it can also be written

    D=v rho-Pi_pre,
    Pi_pre(v)=integral v_0 p_(omega,u)(v)dpi_x(omega).

Keeping D as one object avoids an invalid subtraction of two globally
nonintegrable currents for stable orders at most one.

## UFS5. Exact posterior form after a full Gaussian observation

For clarity take scalar-block covariance

    S=[[e,b],[b,c]] tensor I_d,   ec-b^2>0,

and observe the physical current phase `(X,V)` by the centered Gaussian
G_S. Denote its density by m, its coefficient-weighted matrix density by
Q_C, and the convolved error by E_S. Common convolution of UFS7 gives

    div_v Q_C= -D_S/(q u)+E_S.                            (UFS9)

This statement remains valid if the original spatial marginal is singular.
When the incoming-velocity posterior is written locally as
`Pi_pre,S=Pi_pre*G_S`, Gaussian integration by parts gives the exact form

    D_S=v m+b grad_x m+c grad_v m-Pi_pre,S.                (UFS10)

In particular the incoming posterior appears in the same identity as the
mixed spatial score. It cannot be omitted or replaced by an unconditional
mean. Common observation and Jensen preserve the error energy:

    q integral_eta^1 integral |E_S|^2/m dx dv du<=C.        (UFS11)

The covariance S may vary measurably with u; the Jensen inequality is
pointwise in u. A power-weighted version requires its own density or
relative-cap factor. UFS11 alone is not a uniform estimate for
`integral m^(p-2)|E_S|^2` when p>1.

## UFS6. Keep the signed current in the entropy equation

The following exact formula identifies the missing term. Suppose S=S(u)
is a full future observation covariance with

    S'(u)=-theta q diag(0,I_d),

as it is when the remaining part of the current bridge is removed from
one fixed terminal Gaussian Gram matrix. Work at positive covariance and
with any required cutoffs. The actual current bridge forward equation is

    partial_u m=(q/2) div_v^2(Q_C-theta m I).

For `H_p(u)=integral m^p`, `1<p<2`, integration by parts and UFS9 give

    H_p'
      = p(p-1)/(2u) integral m^(p-2) grad_v m . D_S
        -q p(p-1)/2 integral m^(p-2) grad_v m . E_S
        +theta q p(p-1)/2 integral m^(p-2)|grad_v m|^2.
                                                               (UFS12)

Equivalently, UFS10 expands the first term into

    -d(p-1)/(2u) H_p
      +p(p-1)/(2u) integral m^p grad_v log m .
             [b grad_x log m+c grad_v log m-Pi_pre,S/m].   (UFS13)

Both the incoming-velocity posterior and the mixed score are signed.
This is the exact cancellation lost by estimating the coefficient gradient
separately. For a constant frozen Gaussian variance and a point incoming
velocity, the error E_S vanishes; the remaining terms reproduce the
ordinary Gaussian entropy derivative exactly.

All factors q and 1/2 are fixed by using actual Gaussian covariances:
the covariance per bridge fraction is q C, whereas C is the covariance
per unit operational time. With the alternative half-covariance heat
convention both factors change together.

## UFS7. What this does and does not pay

This calculation isolates a real actual-bridge structure beyond arbitrary
uniform operational ellipticity. The bounded tilt has an entropy-paid
remainder, while the incoming-velocity part is universal. It applies to
the existing law through OBC/SLC and does not differentiate a rough frozen
row across states.

The error bound still costs a constant per current bridge before another
weight or scale gain; summing it over all small clock atoms is not
legitimate. More importantly, UFS12 leaves the incoming posterior current
in UFS13. Its evolution across successive physical atoms must be used,
or estimated by another signed identity, before a spatial trace follows.
The frozen-prior WOR example is compatible with every single-bridge
formula here; it shows why these identities must be coupled to the actual
pre-jump evolution rather than applied to unrelated frozen priors.
