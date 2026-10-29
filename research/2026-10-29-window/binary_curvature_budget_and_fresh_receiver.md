# Curvature-sensitive binary current and the paid fresh-velocity source

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** written auxiliary refinements, author reconstructed;
independent review requested. The original exact target remains unresolved.

The mark contrast in OCC can be large even where the posterior hardly
changes. This note retains the actual posterior curvature and the odd
first-difference dissipation. It also pays the resulting normalized
current at a literal fresh-velocity receiver source of the original law.
Propagation through positive physical age is a separate, unpaid step.

## CBR1. Exact paired integrand and a smaller necessary budget

Use the original immutable-tag setting and the standard SFC copy from
OCC. At one physical time and one observation point write b=E[I|O],
v=b(1-b), a=E[k-A|O], and delta k=E[k|O,I=1]-E[k|O,I=0].
Both a and delta k are even in the receiving increment w. Put

    S(o,w)=b(o+w)+b(o-w)-2b(o),
    Aodd(o,w)=b(o+w)-b(o-w).

The paired full signed current integrand is exactly

    j(o,w)=v delta k S
                     -(a/4)[S^2+Aodd^2].              (CBR1.1)

This follows from
(b(o+w)-b(o))^2+(b(o-w)-b(o))^2=(S^2+Aodd^2)/2.
Completing the square in S gives a second exact form,

    j=-(a/4)(S-2v delta k/a)^2
                       +v^2(delta k)^2/a-(a/4)Aodd^2. (CBR1.2)

Consequently

    j_+ <= U(o,w),
    U=min{v(delta k S)_+,
                  [v^2(delta k)^2/a-(a/4)Aodd^2]_+}.  (CBR1.3)

Define the nonnegative quantities

    R(t,h)=D(t,h)^(-1) integral p_h integral j_+ nu(dw),
    B(t,h)=D(t,h)^(-1) integral p_h integral U nu(dw). (CBR1.4)

They are finite for h>0 by the same relative-score second-difference
majorants as SAC. They satisfy

    T_res/D <= R <= B <= N/h,                         (CBR1.5)

where N is OCC2's mark-contrast upper bound. In particular the exact
diagonal identity remains

    d/dh log D(t0-h,h)=T_res(t0-h,h)/D(t0-h,h),         (CBR1.6)

and the original finite-alpha theorem yields the strictly more
discriminating necessary estimate

    integral_J integral_(h_alpha)^H R(t0-h,h)dh dt0
       >=theta |J|log(1/alpha)-C_J.                  (CBR1.7)

The same lower bound therefore holds for B. Unlike N/h, these
quantities vanish wherever all posterior increments vanish, however
large the between-tag coefficient contrast is. The sign of delta k S
and the odd-difference square have not been discarded in (CBR1.3).

## CBR2. Uniform vertical smoothing pays the normalized curvature budget

Let a finite tagged phase prior, of any mass, have the product form

    mu(dx,dI) tensor r_ell(v)dv,                       (CBR2.1)

where r_ell is a strictly positive probability density satisfying

    |D_v r_ell|<=C ell^-1 r_ell,
    |D_v^2 r_ell|<=C ell^-2 r_ell.                    (CBR2.2)

Allow an arbitrary latent, past-dependent increment-even multiplier
in the original stable interval. No independence of this multiplier
from I, x or v is required. Observe the same standard future copy.
Then for every h>0,

    R(h)<=B(h)<=C/(ell^sigma+h),
    integral_0^H B(h)dh<=C log(1+H/ell^sigma).        (CBR2.3)

If one tag has zero prior mass, every current is zero and that case
is understood separately. Otherwise D>0 because the copy is positive.

Proof. The two observed tagged densities are

    p_i=(mu_i tensor r_ell)*g_h.

Their vertical derivatives can fall on r_ell instead of g_h.
Positivity of convolution preserves the relative bounds (CBR2.2),
even when mu_i is singular in position. SFC independently supplies
the same bounds at scale h^(1/sigma). Thus both first and second
relative scores hold at the improved scale

    rho=max(ell,h^(1/sigma)).

The logistic calculation of SAC2 gives
|D_v^2 b|<=C rho^-2 v and the corresponding relative ambiguity
translation bound. For |w|<=rho this gives
U<=C v^2 |w|^2/rho^2. For larger marks use
U<=v^2(delta k)^2/a<=C v^2. Integrating all marks proves

    integral p integral U nu <=C rho^-sigma A2.

Divide by D, use A2/D<=1/4, and note that
max(ell^sigma,h) is comparable with ell^sigma+h. Integrating h
gives (CBR2.3). This proof retains the actual attached latent
coefficient; it does not replace the current by an additive one.

## CBR3. The product prior is a literal original receiver source

A convenient choice is the smooth stable-tail probability density

    r_ell(v)=c_(d,sigma) ell^-d
                 (1+|v|^2/ell^2)^[-(d+sigma)/2].      (CBR3.1)

Its explicit logarithmic derivatives verify (CBR2.2). Fix a velocity
cutoff R0>=1. For every departure |v|<=R0,

    |v'-v| <=sqrt(2)(R0+ell)
                                (1+|v'|^2/ell^2)^(1/2).

The original lower stable bound therefore dominates the receiving
kernel

    J_z(dv')=1_(|v|<=R0) q_(R0,ell) r_ell(v')dv',
    q_(R0,ell)=lambda ell^d /
       [c_(d,sigma) 2^((d+sigma)/2)(R0+ell)^(d+sigma)]. (CBR3.2)

Mark the original jumps with acceptance probability equal to this
subkernel divided by their full original density. This is a finite
channel of rate at most q_(R0,ell); it is used only to identify a
positive source. No jump is removed from the physical law.

Its exact tagged receiver compensator at physical time t is

    q_(R0,ell) dt
       [E(1_(|V_t|<=R0) delta_(X_t,I))]
                                      tensor r_ell(v')dv'. (CBR3.3)

Thus its receiver prior is precisely of the product form in CBR2.
Its total mass and the two tag proportions may depend on t; the
normalized estimate (CBR2.3) is independent of them. The bound is
valid for whichever admissible latent coefficient is subsequently
attached to these source records. For a state coefficient it can in
particular be evaluated at the receiving state. No right-limit
claim about a merely predictable control at the exact jump time is
needed for this uniform interface.

This selected channel is generally not increment-even. That causes
no hidden drift here, because it is not subtracted and no residual
kinetic law is declared. The full original compensator remains
unchanged. Using the channel as if its removal preserved the
even-kernel class would be an incorrect additional step.

On the sharp family, the original jump-energy bound also pays the
receiver classifier error on this source, by the same split through
the departure value as OCC3. None of this says that a positive-age
descendant law retains the product convolution factor (CBR2.1).

## CBR4. Actual fixed-horizon calibration of the cruder contrast metric

Here is a genuine dynamic test distinguishing N/h from the smaller
curvature budget. It is not a common-state sharp-family counterexample.
Choose two initial positions and one common initial velocity law,
an immutable fair tag I, and two distinct rates a0,a1 in the stable
ellipticity interval. Under tag i, run the actual additive kinetic
stable law with multiplier a_i on a fixed positive horizon.

This is one conservative predictable law whose coefficient retains
the initial tag. At every t>0 the two phase densities are strictly
positive and smooth. On a compact positive-time interval t in [u,T],
their first and second relative vertical scores are uniformly bounded
at scale u^(1/sigma), by the same additive-kernel score input as SFC.
Convolution with the reference observation preserves those bounds.
The proof of CBR2 therefore gives

    B(t,h)<=C/(u+h),       t in [u,T],
    integral_0^H B(t,h)dh<=C log(1+H/u).              (CBR4.1)

In contrast, delta k_h=a1-a0 is constant. The large-mark term in
OCC2 gives the pointwise lower bound

    Gamma_h >=h integral_(|w|>h^(1/sigma))
                    (a1-a0)^2/(max(a0,a1)-A) nu(dw)
                =c_(d,sigma)(a1-a0)^2/(max(a0,a1)-A)>0.

On one fixed observation ball, both convolved tagged densities are
bounded below and their sum is bounded above, uniformly for
t in [u,T] and sufficiently small h. Hence A2(t,h)>=c>0.
Since D<=1/4, it follows that N(t,h)>=c'>0 there. Thus

    integral_0^H N(t,h)dh/h=infinity,

although the curvature-sensitive budget in (CBR4.1) is finite.

The diagnostic lacks both an approximately immutable deterministic
phase field and the LSP common-state colored coefficient. Its
strict conclusion is that a generic upper bound on N cannot follow
from stable characteristics and two initial spatial anchors alone.
It does not refute an upper bound on B or R using the original
sharp field. In particular it is not substituted for the common-state
or original-profile obligation.

## CBR5. The remaining concrete propagation problem

The original receiver source has a finite normalized curvature budget
at age zero, uniformly over arbitrary spatial tag geometry. The actual
sharp family requires the divergent budget (CBR1.7) over a fixed
positive physical interval. A useful new estimate would propagate
the paid source information through the actual future law and bound
the contribution with observation horizon smaller than physical age.

Neither a frozen product-prior calculation nor the existence of the
finite receiver source supplies that propagation. In particular,
an unproved statement that the descendant remains a velocity
convolution would insert precisely the missing smoothing assertion.
This note isolates the paid source and the remaining age contribution
without making that substitution.

## Dependencies and exact versions

- `binary_original_law_contrast_clock.md`, blob
  `fb2e20dbd91e1c47bc583e757cc92b622ba3a33c`, OCC1--4.
- `binary_squared_ambiguity_current.md`, blob
  `ec8c7d7969fa34837f96dcd64cad3fe875173d6e`, SAC2--3.
- `../../standard_unrevealed_future_copy_balance_20261027a.md`, blob
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, SFC1--3 and its
  explicitly stated additive-kernel relative-score input.

CBR1--4 are elementary calculations from these interfaces. No
source-receiver symmetry, Markov uniqueness, or full phase density
of a general actual law is assumed.
