# The complete capped resolvent has a paid Markov evolution in mean age

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: RSE.
Status: **written exact scale evolution and energy; independent audit requested**.

The mean age can vary while the actual birth measure stays fixed.
Complete exponential arrivals, including the true terminal record,
then form a common Markov family in logarithmic mean age. Its receiving
measure is absolutely continuous with respect to its ordinary measure.
Thus its ordinary posterior has an exact full receiving-square identity,
without a new trace premise. The total scale budget is bounded by the
selected true-terminal risk, hence by the original native risk. No
independent spatial or kinetic observation is commuted through this
family.

## 1. Fix the actual birth before varying the mean age

Use HSA v2's actual common Hunt family `Q_(s,t)` on a fixed buffered
physical horizon, a true selected birth `S in [a,b]`, and a fixed terminal
`T>b`. Let `E in F_S` be the selection event and `I` an immutable bit
whose conditional postbirth future has the common family. The finite
birth measure is

    B(ds,dz,di)=P(E,(S,Z_S,I) in (ds,dz,di)),
    p=B(total)<=1.                                      (RSE1)

Its first-source survival flag, incoming restrictions, permitted
prebirth selection, and true receiving velocity are retained. The
original native tag and IBR's once-assigned spatial birth tag are both
allowed. In the latter case the decoder used to assign the tag is
chosen once and then frozen.

Everything in `B`, `Q`, and `T` is fixed while `h>0` varies. In
particular, differentiating a source radius, selecting a new birth
event, or recomputing the birth tag with `h` is not part of this result.

Adjoin physical time to the state, and freeze at the TRUE terminal
time and phase. On `E_T=[a,T] x phase`, define the common semigroup

    (P_u F)(s,z)
      =Q_(s,min(s+u,T))[F(min(s+u,T),Z)],  u>=0.        (RSE2)

At time `T` the state `(T,z)` is absorbing. Chapman--Kolmogorov for
`Q` gives that for `P`; no physical state is replaced by a cemetery
point. Put

    R_h=int_0^infinity h^(-1)e^(-u/h) P_u du,
    mu_h=B R_h.                                       (RSE3)

This is exactly HSA's COMPLETE arrival measure:

    mu_h(dt,dz,di)
       =h^(-1) M_h(t,dz,di)dt
            +delta_T(dt) M_h(T,dz,di).                 (RSE4)

It has total tag masses `B_i(total)` for every `h`. The interior
measure `M_h dt/h` by itself is not RSE3 and does not have the
semigroup identities below.

## 2. A positive scale transition and an independent increasing clock

For `0<r<h`, the ordinary resolvent identity gives

    R_h=R_r K_(r,h),
    K_(r,h)=(r/h) Id+(1-r/h)R_h.                       (RSE5)

All kernels on the right are positive probability kernels. Moreover

    K_(r,h)K_(h,k)=K_(r,k),       0<r<h<k.             (RSE6)

One direct verification uses
`R_h R_k=(k R_k-h R_h)/(k-h)`; substituting this into the product in
RSE6 cancels the `R_h` term. Thus `mu_h` is a common Markov evolution
in the scale variable. In logarithmic scale `ell=log h`, its generator
is the finite-rate kernel

    G_ell=R_(exp ell)-Id.                               (RSE7)

Here is an explicit realization on the SAME original physical path.
Independently of that path and the selected birth, take a Poisson
random measure on `(0,infinity)^2` with intensity

    (ds/s) e^(-e)de.

Set `A_h=sum_(s<=h) s e`. The sum is finite almost surely on every
bounded scale interval, since its expectation is `h`. It is increasing,
has right-continuous paths with left limits, and tends to zero as
`h` decreases to zero. Its Laplace transform is

    E exp(-lambda A_h)
       =exp[-int_0^h (1-(1+lambda s)^(-1))ds/s]
       =(1+lambda h)^(-1).                             (RSE8)

Hence `A_h` is exponential with mean `h`. Its independent increment
from scale `r` to scale `h` has distribution

    (r/h) delta_0+(1-r/h) Exp(mean h),                  (RSE9)

as follows by taking the ratio of the transforms in RSE8. Define

    Y_h=(min(S+A_h,T),Z_(min(S+A_h,T))).               (RSE10)

The original path is continued after its actual birth; at the cap its
true time and phase are frozen. Conditional on the scale history, the
future physical continuation has the common family, so `Y_h` has
the transitions RSE5. This uses the strong Markov property at the
independent-clock inspection times, not a new physical process.

On each compact interval of `ell` the scale clock has only finitely
many jumps, at rate one. A jump at scale `h` advances the physical
path by an independent exponential mean-`h` duration, with the cap
retained. Infinite accumulation is only at scale zero. Also
`A_h -> infinity` almost surely as `h -> infinity`: monotonicity and
`P(A_h<=L)=1-exp(-L/h) -> 0` prove this for every finite `L`.

## 3. The receiving prior is dominated by the ordinary prior

Write

    nu_h=mu_h R_h=B R_h^2.

The square of the exponential resolvent is the gamma-age mixture

    R_h^2=int_0^infinity (u/h) h^(-1)e^(-u/h)P_u du.
                                                        (RSE11)

Before the cap, an arrival from birth time `s` has age
`u=t-s<=T-a`, and the ratio of the two age densities in RSE11 and
RSE3 is `u/h`. At the cap, integrating over `u>=T-s` gives the
ratio `1+(T-s)/h`. Therefore, as finite measures on the full time
and phase space, and separately for each tag,

    nu_(h,i) <=[1+(T-a)/h] mu_(h,i).                    (RSE12)

In particular, an ordinary `mu_h` posterior is defined `nu_h`-almost
everywhere as well. This receiving domination includes the cap; it
does not follow by deleting the terminal atom. The measures `mu_h`
for different strictly positive `h` are mutually absolutely continuous,
because all the exponential age weights are strictly positive.

Differentiation of the age weight gives, in total variation locally
on `0<h<infinity`,

    h partial_h mu_(h,i)=nu_(h,i)-mu_(h,i).             (RSE13)

This also follows from RSE5. The total variation differentiability
is immediate by dominated differentiation of the exponential density
on compact `h` intervals; the tagwise birth measures are finite.

## 4. Exact quadratic posterior dissipation in scale

Define the ordinary posterior and homogeneous quadratic risk by

    b_h=dmu_(h,1)/dmu_h,
    rho(h)=int b_h(1-b_h)dmu_h.

The risk is locally absolutely continuous in `log h`. RSE12--13 and
the bounded derivatives of the quadratic perspective imply

    d_(log h) rho(h)
      =int mu_h(dy) R_h(y,dy')
                        |b_h(y')-b_h(y)|^2
      =: E_h >=0                                      (RSE14)

for almost every `h`. One can derive this without differentiating
`b_h` itself. For `F(mu)=int b^2 dmu`, the component derivatives are
`Phi_i(b)=2i b-b^2`. Applying them to RSE13 gives

    d_(log h)F(mu_h)
      =int mu_h(dy)R_h(y,dy')
          [2b_h(y')b_h(y)-b_h(y')^2-b_h(y)^2]
      =-E_h.

The total tag mass is fixed, so this is RSE14. A common dominating
finite measure on a compact scale interval justifies the perspective
chain rule. Its derivatives are bounded; zero-mass sets cause no term.

The identity includes the exact ordinary receiving refit. Let
`beta_h=dnu_(h,1)/dnu_h` be the TRUE posterior on the receiving prior.
Conditional Pythagoras gives

    E_h=Risk(nu_h)-Risk(mu_h)
            +int nu_h|beta_h-b_h|^2.                  (RSE15)

The first term is nonnegative by the common channel `R_h`. Thus both
the actual scale-channel information loss and the receiving-prior
refit of the SAME ordinary posterior are paid by `E_h`. No fit on a
different copied prior occurs in this formula.

For a finite scale interval this yields the exact identity

    int_(h_0)^(h_1) E_h dh/h=rho(h_1)-rho(h_0).         (RSE16)

All physical tails have been included inside the conservative common
kernel `R_h`; no finite velocity cutoff is needed for this finite-rate
scale identity.

## 5. Both scale endpoints and the native budget

Let `B_T` be the selected true-terminal tagged measure, with physical
time recorded as `T`. The common channel that takes any state
`(t,z)` to `(T,Z_T)` sends every `mu_h` to `B_T`. Hence

    Risk(B)<=rho(h)<=Risk(B_T).                        (RSE17)

Both limiting equalities hold. As `h` decreases to zero, `A_h` tends
to zero and the postbirth physical path is right-continuous. For the
upper bound on the limiting risk, approximate the birth posterior in
`L^2(B)` by bounded continuous functions on the time and phase state,
and use such a function as an estimator after `R_h`. Its loss converges
by right continuity and bounded convergence. Data processing gives
the other inequality. Thus

    lim_(h down 0)rho(h)=Risk(B).                       (RSE18)

As `h` increases to infinity, the chance of inspecting before the
cap is at most `(T-a)/h`. Coupling to the same true-terminal state
therefore gives convergence of `mu_h` to `B_T` in total variation.
Quadratic Bayes risk is Lipschitz with respect to the sum of the
tagwise total variation norms, since every admissible loss is bounded
by one. Consequently

    lim_(h up infinity)rho(h)=Risk(B_T).                (RSE19)

Monotone convergence in RSE16 proves the full-scale budget

    int_0^infinity E_h dh/h
       =Risk(B_T)-Risk(B).                             (RSE20)

For the original native bit, the ordinary original-law posterior at
the deterministic time `T` is an allowed estimator on the selected
terminal record. If its native physical risk is `rho_phys(T)`, then

    Risk(B_T)
       <=E[1_E (I-b_phys(T,Z_T))^2]
       <=rho_phys(T)<=C D.                            (RSE21)

Thus the full integral in RSE20 is bounded by `C D`. In particular,
every complete exponential-arrival risk is bounded by the original
deterministic-terminal risk. This improves the numerical stopping
estimate `4rho_phys(T)` used as a sufficient bound in frozen EBT.
It does NOT improve OPS's error for evaluating the SAME original
posterior at an arbitrary stopping time: the posterior here is
refitted on its complete selected arrival record.

For IBR's immutable spatial birth tag `J`, the birth risk is zero and
the terminal selected risk is bounded by

    rho_phys(T)+P(E,I!=J)
       <=C[D+bar_h sqrt(D)],                           (RSE22)

where `bar_h` is the fixed age used once to choose that birth decoder.
The scale variable `h` in RSE20 remains free after this choice.

## 6. Entropy and a same-prior scale derivative consequence

The same perspective calculation for a finite convex `C^2` function
`Psi` gives the Bregman integrand with orientation

    D_Psi(b_in,b_receive)
       =Psi(b_in)-Psi(b_receive)
                   -Psi'(b_receive)(b_in-b_receive).

For Bernoulli entropy, first use
`Psi_epsilon(x)=(x+epsilon)log(x+epsilon)
                +(1-x+epsilon)log(1-x+epsilon)`.
Its Bregman integrands increase as `epsilon` decreases to zero,
since its second derivative increases. Passing to the limit gives

    int_0^infinity dh/h int mu_h(dy)R_h(y,dy')
       KL(Bern(b_h(y)) || Bern(b_h(y')))
       =H(I|B_T)-H(I|B).                              (RSE23)

Here conditional entropy is integrated against the finite measure;
no hidden normalization by a small time fiber occurs. Boundary
values use the usual KL convention. The right side is finite and
at most `C D log(e/D)` for the original native bit. This follows from
the standard binary entropy bound in terms of integrated quadratic
risk, applied to RSE21. The statement remains valid with the budget
in RSE22 for the once-assigned birth tag.

There is also an exact derivative relation on the ordinary prior.
With `c_h=dnu_h/dmu_h`, RSE13 gives

    partial_(log h)b_h=c_h(beta_h-b_h).                (RSE24)

On `{c_h=0}` both sides are zero. In particular,

    int mu_h |partial_(log h)b_h|
       <=sqrt(p int nu_h|beta_h-b_h|^2)
       <=sqrt(p E_h).                                (RSE25)

Thus the integrated ordinary-prior variation over a fixed logarithmic
scale interval is at most
`sqrt(p log(h_1/h_0)[rho(h_1)-rho(h_0)])`. This does not compare
ordinary posteriors on an arbitrary changed prior.

## 7. Exact scope for the communication problem

RSE supplies a common positive scale channel, full receiving energy,
and a paid same-field receiving refit. The physical time coordinate
and true terminal atom are essential parts of that result. A genuine
velocity-product birth is preserved as the initial record but is not
asserted to remain a product after positive scale.

For an additional common independent observation `C`, the copied
measure is `mu_h C` and its derivative is

    h partial_h(mu_h C)=(mu_h R_h)C-mu_h C.            (RSE26)

This is not replaced by `(mu_h C)(R_h-Id)`: the copy generally does
not commute with the state-dependent physical resolvent, and physical
time must remain in the record. The posterior on `(mu_h R_h)C`
differs from both the ordinary `b_h` and the posterior on `mu_h C`.
Any proposed copied current or scale schedule must retain this
changed-prior term. The exact copied calculus is investigated in a
separate note by `/root/coefficient_potential`.

This result does not establish a spatial communication lower bound,
nor a coarse overlap for `R_h` itself. The exact target remains open.

## Sources and provenance

- HSA v2, `hidden_first_source_age_resolvent_and_exact_faces.md`, blob
  `f217602b466765f49bdaad921292c9c1f033e22b`: complete capped arrivals,
  true first birth, and fixed source conventions.
- EBT, `exponential_source_posterior_receiving_trace.md`, blob
  `1dd8b14c7c326386d61b02519ead8a9cdb0bb2b7`: own occupation trace and
  the earlier sufficient stopping-risk bound.
- IBR, `immutable_spatial_birth_relabel_and_actual_resolvent.md`, blob
  `f666e8fc893bb26015b7d242f41ad13562bd32de`: once-assigned birth tag
  and its observation-stable mismatch.
- OPE, `ordinary_posterior_entropy_and_birth_refit.md`, blob
  `7e75527099130cefe69ec7695c68548b51a0f2f1`: entropy orientation and
  the native binary entropy bound.

A targeted repository search for `resolvent identity`, `resolvent
scale`, `scale resolvent`, and the explicit scale transition found no
earlier copy of this capped scale-energy argument. The elementary
resolvent identity itself is standard; the stated use keeps the
actual saved native prior and every physical face.
