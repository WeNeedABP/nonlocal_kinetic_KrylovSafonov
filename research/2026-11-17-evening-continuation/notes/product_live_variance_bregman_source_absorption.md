# Live variance sources paid by the same discrete reserve, without a leverage clock

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **MSC28**, version 1.
Status: complete fixed-regularization source estimate; independent audit
requested. The regularization baseline and native fine limiting order
remain genuine obligations.

## 1. Exact normalized moment geometry

For a label f in [0,1], a normalized moment state is S=(u,v) with
0<=u<=1 and u^2<=v<=u. Put V=v-u^2. At fixed 0<p<=1/2 and
0<epsilon<=1 define

    g(S)=(V+epsilon)^p.

For sender S and receiver T write

    s=V_S+epsilon, t=V_T+epsilon, d=u_S-u_T.

The concave Bregman divergence, in the SENDER orientation needed by
the physical jump, is

    B_g(S,T)=g(T)+grad g(T) dot(S-T)-g(S)
       =B_power(s,t)+p t^(p-1)d^2,
    B_power(s,t)=t^p+p t^(p-1)(s-t)-s^p>=0.             (MSC1)

The equality follows by writing v_S-v_T as
V_S-V_T+(u_S-u_T)^2+2u_T(u_S-u_T). It is important that the
mean-difference term has the RECEIVER weight t^(p-1).

The perspective tangent loss at an original label f is GMC19:

    ell_S(f)=s^p+p s^(p-1)[(f-u_S)^2-V_S].

Its label-gradient difference has the exact decomposition

    partial_f ell_T(f)-partial_f ell_S(f)
       =2p t^(p-1)d
          +2p[t^(p-1)-s^(p-1)](f-u_S).                 (MSC2)

## 2. One-dimensional power co-coercivity

If a convex C^2 function F on an interval has 0<=F''<=L, then

    |F'(x)-F'(y)|^2
       <=2L[F(x)-F(y)-F'(y)(x-y)].                     (MSC3)

This does not require a gradient step outside the interval. For x>y,
write A=integral_y^x F'' and the right Bregman divergence as
integral_y^x(x-r)F''(r)dr. Among nonnegative densities bounded by L
with total A, this weighted integral is minimized by placing density L
on the rightmost interval of length A/L, giving A^2/(2L). The case
x<y is the reflected argument. Approximation gives the same statement
for bounded second derivatives almost everywhere.

Apply MSC3 to F(r)=-r^p on [epsilon,5/4]. Then

    [p t^(p-1)-p s^(p-1)]^2
         <=2p(1-p)epsilon^(p-2) B_power(s,t).           (MSC4)

Squaring MSC2, using |f-u_S|<=1 and MSC1, proves

    |partial_f ell_T(f)-partial_f ell_S(f)|^2
       <=8p epsilon^(p-1)B_g(S,T)
           +16p(1-p)epsilon^(p-2)B_power(s,t)
       <=24p epsilon^(p-2)B_g(S,T).                    (MSC5)

This uniform estimate is sharper than obtaining a one-sided Bregman
bound from the ratio of the largest and smallest Hessian eigenvalues
on the entire moment domain. No such domain extension is needed.

For any real native label increment D and eta>0, Young's inequality
therefore gives

    D[partial_f ell_T(f)-partial_f ell_S(f)]
       >=-eta B_g(S,T)
           -(6p/eta)epsilon^(p-2)D^2.                 (MSC6)

## 3. The exact same sender reserve

At an observation y let P_y be the total density and S_y its normalized
first and second label moments. Directly averaging the perspective
tangent loss against the SENDER label measure gives

    integral m_y(df)[ell_(y+h)(f)-ell_y(f)]
                              =P_y B_g(S_y,S_(y+h)).   (MSC7)

Thus the constant-row physical current is a nonnegative sender
Bregman integral pointwise in the observation. The paired common-row
reserve D_h of GMC28 satisfies

    D_h/2=(1/2)sum_(+,-) integral
                         P_y B_g(S_y,S_(y+-h)).         (MSC8)

This is precisely the orientation in MSC6. No replacement by a
receiving-normalized measure or by a refitted posterior is involved.

## 4. A reserve retained for ALL original marks

For the actual even row lambda<=q<=Lambda, split only its coefficient
algebraically as

    q=lambda/2+(q-lambda/2).

Both terms use the SAME original prior, labels, Gaussian observation,
physical mark and receiving phase. The residual row remains even in
[lambda/2,Lambda-lambda/2]. GMC28's full finite-mark lower clock applied
to that residual, together with the exact constant-row identity, gives

    J_frozen,h>=(lambda/4)D_h
                  -p C min(b_h,1)E_epsilon,
    b_h=h^T Gamma^(-1)h.                               (MSC9)

Here C depends only on lambda,Lambda. Unlike an estimate which drops
the reserve on large marks, MSC9 permits native cross-source absorption
on every original mark. This is an algebraic decomposition of the
current, not a substitution of a new physical law.

## 5. Full live jump source and absorption

Use GMC21's exact forward live-label correction for the actual field F.
The sender value f=F(z) is held fixed while Gaussian backprojecting.
For a displacement h and native increment D=F(z+h)-F(z), the mixed
term is the Gaussian average of

    D[partial_f ell_(y+h)(f)-partial_f ell_y(f)].

There is in addition the exact NONNEGATIVE receiving square

    p D^2 C[(V+epsilon)^(p-1)](z+h).                   (MSC10)

Apply MSC6 before integrating the original sender measure and its
actual coefficient q. The Bregman term does not depend on its latent
label f, so q<=Lambda and MSC8 bound its paired integral by
eta Lambda D_h/2. Choose

    eta=lambda/(4Lambda).

Combining with MSC9 retains the reserve lambda D_h/8. At the paired
mark level, the exact result is

    J_frozen,h+N_jump,h
       >=(lambda/8)D_h-p C min(b_h,1)E_epsilon
          -C_(lambda,Lambda) p epsilon^(p-2) Gamma_h
          +Q_receiving,h,                              (MSC11)

where Gamma_h is the actual paired sender average of q D^2 and
Q_receiving,h is the nonnegative paired square in MSC10. Both are
computed on the original prior and original mark. Integrating all
small, medium and large stable marks gives

    J_frozen+N_jump
       >=(lambda/8)integral D_(Lw)nu(dw)
          -p C kappa^sigma E_epsilon
          -C p epsilon^(p-2) mu Gamma_q(F,F)
          +Q_receiving,
    kappa=||Gamma^(-1/2)L||.                            (MSC12)

The native bracket payment has NO kappa factor and NO logarithmic
observation-width factor. Positive epsilon makes all these full-row
tests legitimate; no separate unregularized infinite-current
subtraction has been made.

The forward drift source satisfies the independent bound

    |N_drift|<=2p epsilon^(p-1) mu |b_F|,               (MSC13)

because |partial_f ell_y(f)|<=2p epsilon^(p-1). A signed finite-
variation source can be treated by the same bounded label variation
at fixed epsilon, with its actual interpolation at any atom. No
half-power improvement is inferred from an ordinary conditional
variance when that source may concentrate on exceptional labels.

## 6. Actual Gaussian copy, exits, and what remains

The reserve in MSC12 is the same one used in GMC18 and DFG28's
kinetic Fisher comparison. The covariance coefficient may be chosen
as the corresponding smaller structural fraction to pay a genuine
backward Gaussian heat derivative while retaining a physical adverse
clock proportional to p. The exact ellipsoid, time normalization and
all covariance derivatives remain those of the selected DFG family.

For an ordinary classical same-law field, this yields a complete
fixed-epsilon source budget proportional to

    p epsilon^(p-2) E integral Gamma_q(F,F)dt
       +p epsilon^(p-1) E TV(A).                       (MSC14)

If a legitimate stopped application removes paths, every true
receiving loss is additional. Its regularized tangent loss is bounded
by a constant of order 1+p epsilon^(p-1), independently of receiver
position and Gaussian floor. This observation does not declare the
true exit mass small or replace it by an ordinary-copy density.

At a fixed epsilon, a horizon-averaged integrating weight
(T-s)^(-gamma) with gamma<1 pairs with the native measures in MSC14
at a cost independent of the Gaussian fine floor. This follows by
Tonelli and integral_0^H r^(-gamma)dr<infinity. It is a real gain over
estimating the mixed source by a Gaussian leverage norm.

It is not a complete native argument. The regularized identity fine
face is epsilon^p times the alive mass. Under a critical integrating
factor its positive baseline cannot simply be discarded. Letting
epsilon vary adds its actual derivative and increases the native
source constants in MSC14. The unregularized zero fine face also has
no established uniform approach rate over all native classical
approximations. Those endpoint and limiting-order obligations remain.

## 7. A limit to purely snapshot square completion

Even the exact positive receiving square does not imply that the
remaining physical clock is pointwise proportional to the field's
fold height rather than E_epsilon. Hide two label populations on
distinct spatial slices within a common positive x-Gaussian floor,
with the velocity distributions from an actual negative-current
diagnostic such as RMP28. Choose an instantaneous smooth F(x),
independent of v, equal to 0 and 1 on those slices. Then F equals its
original bit on the prior; its fold height and every physical velocity
jump D vanish there. Choose the time jet partial_t F=-v partial_x F
on the local velocity region. The instantaneous b_F also vanishes.
All native terms in GMC21 are therefore zero, yet the frozen Gaussian
current can be strictly negative as the slices become observationally
indistinguishable. The same-bound common row is retained.

This is only a snapshot obstruction. It does not construct a field
maintaining the native transport and jump budgets over a positive
time strip, nor refute a time-integrated native estimate. It shows
why the missing temporal constraint cannot be replaced by an
unproved pointwise cancellation involving only the source or fold
height at that instant.

Sources: GMC28 v1, blob 84384f4090d427bf3c7e03e29db0a94ea8959f01;
GFC28 v1, blob 2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd;
RMP28 v1, blob 395b175c7394ad1bfad3208cd4f13389b314b9e2.
The exact decomposition MSC1 and the epsilon^(p-2) estimate were
derived here and independently reconstructed by `/root/receiving_exit`.
An independent audit of the complete note is still requested.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
