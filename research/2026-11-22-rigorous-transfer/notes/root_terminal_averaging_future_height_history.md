# Terminal averaging also pays a future-height-history defect

Date: 22 November 2026. Author: /root.
Identifier: **HAC35**.
Status: proved conditional integration criterion. The proposed
history-dependent current estimate is NOT established.

## 1. Why this is a distinct remaining interface

TAC35, exact 397d19bca485bbe479f3081393f36e172c0cd6cb,
audited at d5c8b34f8c3207a43df7407b59899fb0422327ab, pays a
terminal-independent finite calendar source measure after averaging
the terminal time. The instantaneous calibrations TSL35 and TCS35
do not test a correction that uses the actual native field's history
over a fixed interval.

This note records a sufficient correction of that latter kind.
It weakens the desired pointwise current statement by permitting
a future local average of a PAID source measure. It does not prove
the resulting current inequality and does not create a new law
after choosing the terminal time.

## 2. One actual history, a signed gap, and the exact unproved premise

Fix 0<T_0<T_1. Use ONE native conservative law and its fields on
[0,T_1], with all physical receivers retained. Let F_T(t) be either
a nonnegative corrected Jensen gap, or the signed JCL35 gray-corrected
functional for a fixed observer family indexed by terminal
T in [T_0,T_1]. The same law is used for EVERY T.

Assume F_T is continuous and locally absolutely continuous on
[0,T). A measure-valued integrated version is also possible with
the corresponding positive-part chain rule; only the stated
absolutely continuous version is needed here. Suppose

    F_T(0)>=z_*>0 uniformly in T,
    (F_T(t))_+=o((T-t)^gamma) as t increases to T,
    0<=gamma<1.                                             (H1)

The fine bound may depend on the fixed classical stage. For the
JCL functional F_R=Z-R int[1-exp(-beta D)]dmu, one has
0<=(F_R)_+<=Z, so any quadratic Gaussian fine estimate for the
smooth fixed-stage Jensen gap supplies H1 for gamma<1<2/sigma.
A fixed B,R and beta=B/H are understood; no parameter derivative
is omitted.

Let nu_0 and nu_1 be finite nonnegative CALENDAR measures on
[0,T_1], both independent of T. To keep the pointwise notation
ordinary, suppose nu_0 has an integrable density a(t)dt.
The history measure nu_1 may have atoms. Define

    K_nu(t,T)=nu_1((t,T))/(T-t).                            (H2)

The actual extra mathematical premise is the COMPLETE current
estimate, valid whenever F_T(t)>0,

    F_T'(t)>=-gamma F_T(t)/(T-t)
                         -a(t)-(b/H)K_nu(t,T),               (H3)

for a structural constant b>=0. The coefficient 1/H is essential.
The premise includes every field reaction, actual covariance copy,
and original source-row term. H3 is not a consequence of joint
convexity, ordinary gray mass, or the static tests in the repository.

On every closed terminal band, K_nu is integrable in t. Since an
absolutely continuous function has derivative zero almost everywhere
on its zero set, the positive part G_T=(F_T)_+ satisfies

    G_T'>=-gamma G_T/(T-t)-a(t)-(b/H)K_nu(t,T)                 (H4)

almost everywhere. At F_T<0 its derivative is zero; at F_T>0 use H3.
Thus no inequality is silently assumed on a negative part of a
signed gray functional.

## 3. Integrating the history term at a fixed terminal time

The integrating-factor calculation used in TAC gives, at almost
every terminal time for which the right side is finite,

    z_*<=T^gamma [
         int_0^T (T-t)^(-gamma)a(t)dt
       +(b/H)int_0^T (T-t)^(-gamma-1)nu_1((t,T))dt ].         (H5)

The fine value from H1 has been taken only at the fixed classical
stage. All terms on the right are nonnegative, so Tonelli and
monotone convergence apply without a cancellation assumption.

For 0<gamma<1 the second integral equals

    (1/gamma) int_[0,T)
       [(T-s)^(-gamma)-T^(-gamma)] nu_1(ds),                 (H6)

with the convention that an atom at s=0 contributes zero.
For gamma=0 it equals

                    int_[0,T) log[T/(T-s)]nu_1(ds).          (H7)

Atoms at T are excluded by the open interval in H2; those endpoints
also affect only a null set of terminal parameters. These are
literal future-history integrals, not bounds on a singular source
by its total mass at each fixed T.

## 4. The terminal average is finite, including gamma=0

The ordinary source term is the TAC bound

    int_(T_0)^(T_1) int_0^T
                    (T-t)^(-gamma)a(t)dt dT
       <= T_1^(1-gamma)/(1-gamma) nu_0([0,T_1]).              (H8)

For the history term, Tonelli gives

    I=int_(T_0)^(T_1) int_0^T
              (T-t)^(-gamma-1)nu_1((t,T))dt dT
     =int nu_1(ds) int_(max(T_0,s))^(T_1)
                         int_0^s (T-t)^(-gamma-1)dt dT.      (H9)

For each s, set u=T-s and v=s-t. Its integration region lies
inside [0,T_1]^2, and the integrand is (u+v)^(-gamma-1).
The length of a section of that square at u+v=r is at most r.
Therefore

    int_[0,T_1]^2 (u+v)^(-gamma-1)du dv
          <=int_0^(2T_1) r^(-gamma)dr
          =(2T_1)^(1-gamma)/(1-gamma).                       (H10)

This proof is valid also at gamma=0, without a spurious 1/gamma
constant. Hence

    I<=(2T_1)^(1-gamma)/(1-gamma) nu_1([0,T_1]).              (H11)

In particular H5 has a finite right side for almost every T.
Average it, use T^gamma<=T_1^gamma, and divide by T_1-T_0:

    z_* <= T_1/[(1-gamma)(T_1-T_0)] *
       [nu_0([0,T_1])+(2b/H)nu_1([0,T_1])].                 (H12)

The harmless factor two uses 2^(1-gamma)<=2.

## 5. Native interpretation and the exact outstanding task

If the actual scalar and baseline sources supply
nu_0([0,T_1])<=epsilon_0+C/H, while the SAME law supplies a
nonnegative native action/height measure with
nu_1([0,T_1])<=C+epsilon_0, then H12 contradicts a fixed z_*>0
by taking H large and then choosing the classical stage so
epsilon_0 is small.

For the signed JCL gray functional, its exact scalar source on
F_R>0 is bounded by a structural multiple of C(t)/H: the
bounded height box and bounded decision bound F_R above, and
its coefficient B,R is fixed. The PGC/DCC identities give
candidate paid nonnegative history measures from actual absolute
material action and full paired curvature. These facts license
the indicated budgets. They do NOT show that one of these measures
controls the missing current through H2--3.

The next executable question is consequently precise: can the
remaining actual kinetic current/copy defect be bounded by

    gamma (F_T)_+/(T-t)
      +(structural/H) nu_1((t,T))/(T-t),

with gamma<1 and one terminal-independent paid history measure,
on one fixed admissible law? One may also investigate analogous
recent-past averages, but none is proved here.

An estimate only with gamma>=1 is not covered: the diagonal
integrability in H10 can fail. Retuning the law separately for each
terminal T is also not covered. This is a conditional closing
criterion, not a resolution or a counterexample to the exact target.

This source was preserved directly through GitHub during the
execution-environment outage; no local save is asserted.
