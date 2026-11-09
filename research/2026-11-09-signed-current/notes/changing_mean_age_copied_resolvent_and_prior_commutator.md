# Changing the mean age leaves an exact second prior increment

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: MRA.
Status: **exact copied-resolvent/source interface and a scoped chronology
diagnostic; independent audit requested**.

RSE gives a positive Markov evolution of the COMPLETE arrival prior in
mean age. Its uncopied posterior energy is paid. Passing a common
observation through that evolution introduces a different receiving
prior from the actual birth prior. This note keeps both refit squares,
derives the exact cancellation available from varying the mean age, and
uses RSE/EBT to separate the posterior changes from the remaining
untagged prior action. No coefficient is differentiated in time or space.

## 1. Fixed birth and complete arrivals

Fix RSE's actual birth measure `B`, common capped physical semigroup,
and terminal time `T`. The true terminal phase is absorbing. Everything
in the birth selection and label is frozen before the mean age varies.
Write

    R_h=(I-h G)^(-1),    mu_h=B R_h,
    nu_h=mu_h R_h=B R_h^2.                         (MRA1)

The resolvent notation denotes the actual positive semigroup integral;
it does not presume a classical generator domain. It includes the
terminal atom. RSE proves, locally in `h>0` in total variation,

    h partial_h mu_h=nu_h-mu_h,
    nu_h <=[1+(T-a)/h] mu_h.                       (MRA2)

Let `C=C_tau` be a common observation channel, held FIXED during an
`h` derivative. It may retain physical time and may be the genuine
kinetic observation. Define

    P=mu_h C,       Q=nu_h C,       Q_B=B C,
    u=dP_1/dP,     r_C(h)=Risk(P).

For a finite tagged measure `Lambda` on the output space, put

    L_u(Lambda)=sum_(i=0,1) int (i-u(o))^2 dLambda_i(o).

Thus `L_u(P)=Risk(P)` and

    L_u(Lambda)=Risk(Lambda)+J(Lambda|P),
    J(Lambda|P)=int Lambda |beta_Lambda-u|^2.        (MRA3)

An ordinary `P` version of `u` suffices on `Q` by MRA2. On `Q_B`, use
the actual copied birth trace when required. Equations involving that
trace are linear test identities, not a claim of differentiability of
the perspective at a zero-mass set. For positive kinetic copies on a
strict ordinary birth-time strip the phase density is positive; endpoint
birth conventions are still retained.

## 2. The age derivative has a plus receiving-refit square

The bounded perspective derivatives and MRA2 give, for almost every
positive `h`,

    h partial_h r_C
       =L_u(Q-P)
       =Risk(Q)-Risk(P)+J(Q|P).                    (MRA4)

The square in MRA4 has a PLUS sign. The receiving prior is
`B R_h^2 C`, not `B C`. A common observation need not intertwine with
the physical resolvent. Consequently, data processing for the
UNCOPIED evolution does not assert monotonicity of `r_C(h)`.

The complete backward physical source action from EAE's convention is

    S_C=Risk(P)-Risk(Q_B)-J(Q_B|P)
       =L_u((mu_h-B)C).                            (MRA5)

It has a MINUS birth-refit square. Resolvent algebra now gives the
exact identity

    S_C-h partial_h r_C
       =L_u((2mu_h-B-nu_h)C)
       =-L_u(B(R_h-Id)^2 C).                       (MRA6)

Equivalently,

    (mu_h-B)-h partial_h mu_h
       =-(B(R_h-Id)^2).                            (MRA7)

Thus the two source/refit expressions do not cancel automatically.
Their difference is a second RESOLVENT increment of the prior, tested
at the CURRENT copied posterior. It is not a second derivative of a
fixed smooth coefficient.

For a differentiable schedule `h=h(tau)`, the explicit age contribution
is `h' partial_h r_C`, with `C_tau` held fixed in this partial
derivative. Hence the combination that occurs alongside a source term
`S_C/h` is

    S_C/h+h' partial_h r_C
       =(1+h')partial_h r_C
          -(1/h)L_u(B(R_h-Id)^2 C).                (MRA8)

The coefficient of the first term vanishes when `h'=-1`. A schedule
such as `h(tau)=tau/log(e/tau)^p` does not have that derivative. Any
additional copy derivative and every physical-time boundary term must
still be included in the full ledger.

In particular, MRA8 is not obtained by replacing EAE's interior prior
by the complete one silently. If the observation retains physical
time, the complete risk is the sum of the interior risk and the true
terminal risk. The interior EAE source term equals MRA5 minus that
terminal risk. An `h` derivative of the complete risk likewise includes
the derivative of the terminal atom. Their masses and age derivatives
are explicit from the cap weight `exp(-(T-S)/h)`. They are exponentially
small for `h` below a fixed terminal buffer, but are not zero.

## 3. What RSE and EBT actually pay after copying

Let

    b=b_h=dmu_(h,1)/dmu_h,
    beta_nu=dnu_(h,1)/dnu_h,
    beta_B=dB_1/dB.

Use EBT's own ordinary birth trace for `b` on `B`. It is the posterior
of the alive exponential occupation, hence also the ordinary posterior
of `mu_h` off the cap. At the cap use the ordinary complete-arrival
posterior. Let

    rho(h)=Risk(mu_h),
    E_h=int mu_h(dy)R_h(y,dy')|b(y')-b(y)|^2,
    e_B(h)=int B|beta_B-b|^2.

RSE and EBT supply

    h partial_h rho=E_h,
    int nu_h|beta_nu-b|^2<=E_h,
    e_B(h)<=Delta_BA,
    int_0^infinity E_h dh/h
       =Risk(B_T)-Risk(B)<=D_* .                   (MRA9)

Here `D_*` is the appropriate original or once-recolored native
budget, and `Delta_BA<=D_*`. The notation does not refit the birth
label as `h` changes. Numerical constants can be absorbed in `D_*`.

Define the actual copy-variance field and its conditional mean by

    psi(y)=int C(y,do)[b(y)-u(o)]^2,
    m(y)=int C(y,do)u(o).

They are bounded Borel functions, with `0<=psi<=1`. At the current
prior,

    L_C(h):=Risk(mu_h C)-Risk(mu_h)=int psi dmu_h.
                                                        (MRA10)

The pointwise algebra

    int C(i-u)^2-(i-b)^2
       =psi+2(i-b)(b-m)                            (MRA11)

has zero cross term after integration against `mu_h`. Applying it to
`nu_h-mu_h`, and using MRA4 and MRA9, proves

    h partial_h L_C
       =int psi d(nu_h-mu_h)
          +2int nu_h(beta_nu-b)(b-m).              (MRA12)

No derivative of `b`, `q`, or `u` has been taken. Applying MRA11 to
`mu_h-B` similarly gives

    S_C-S_Id
       =int psi d(mu_h-B)
          -2int B(beta_B-b)(b-m),                  (MRA13)

where

    S_Id=Risk(mu_h)-Risk(B)-e_B(h).

Combining the two exact formulas yields

    S_C-h partial_h r_C
       =S_Id-E_h
          -int psi d[B(R_h-Id)^2]
          -2int B(beta_B-b)(b-m)
          -2int nu_h(beta_nu-b)(b-m).              (MRA14)

This is the precise alignment furnished by the native traces. The
posterior factors in the last two terms are paid. For example, since
all measures have mass at most `p<=1` and `|b-m|<=1`,

    |birth cross term|<=2 sqrt(p e_B(h)),
    |scale cross term|<=2 sqrt(p E_h).             (MRA15)

More sharply one may retain the respective second factors
`int B|b-m|^2` and `int nu_h|b-m|^2` in Cauchy--Schwarz or Young.
On a finite logarithmic scale interval, the scale cross term has
integral at most

    2sqrt(p D_* log(h_1/h_0)).                      (MRA16)

The positive part of `S_Id-E_h` is at most
`Risk(mu_h)-Risk(B)<=D_*`. These facts do not pay a factor `1/h`
without tracking its size, nor do they pay the untagged term in MRA14.

The exact remaining object is

    -int psi d[B(R_h-Id)^2].                        (MRA17)

Its total signed prior has mass zero, but `psi` can be order one when
the independent observation hides a physically almost-known bit.
Boundedness alone does not make `psi` an admissible kinetic test with
paid transport or collision derivatives. Replacing MRA17 by zero, or
by the RSE posterior energy, would discard the observation's change
of prior. A useful future bound must exploit additional native
transport/source structure or a justified copy-resolvent comparison.

## 4. A fully explicit rapid-time diagnostic

This section tests only the generic assertion that the right side of
MRA6 is automatically second order in `h` for bounded measurable
physical rates and a fixed observation. It is not a kinetic or native
counterexample.

Fix `T>0`, two positive bounded rates `a_- > a_+`, and
`0<eta<1/2`. For each external parameter `delta>0`, consider a symmetric
two-state chain `Z_t in {0,1}` with flip rate

    a_delta(t)=a_- for 0<=t<delta,
               a_+ for delta<=t<=T.

The initial immutable bit `I` is fair and `Z_0=I`. The birth record is
at physical time zero. The complete age observation retains the EXACT
physical time and observes `Z_t` through independent bit-flip noise of
probability `eta`. The true time and state are frozen at `T` before
applying the same channel there.

The family parameter `delta` is FIXED during an `h` derivative. We
then evaluate that derivative at `h=delta`; no derivative of
`a_delta` is included or presumed.

Put `c=1-2eta` and `A_delta(t)=int_0^t a_delta(s)ds`. Conditional on
the retained physical time, the output is a binary symmetric channel
with correlation `c exp(-2 A_delta(t))`. Its Bayes risk is

    r_delta(t)=[1-c^2 exp(-4 A_delta(t))]/4,
    r_delta'(t)=c^2 a_delta(t)exp(-4 A_delta(t))    (MRA18)

almost everywhere. The current copied posterior at time `t` is
independent of the mean-age mixing weight. Therefore the receiving
refit between exponential and gamma-two ages is EXACTLY zero.
At birth, the right-time trace is the original noisy-channel posterior,
so the birth-refit square is also zero.

Integration by parts, INCLUDING the cap, gives

    r_C^(delta)(h)-r_delta(0)
       =int_0^T exp(-t/h) r_delta'(t)dt,

    h partial_h r_C^(delta)(h)
       =int_0^T exp(-t/h)(t/h)r_delta'(t)dt.       (MRA19)

Consequently,

    S_C/h-partial_h r_C^(delta)(h)
       =(1/h)int_0^T exp(-t/h)(1-t/h)
                    c^2 a_delta(t)exp(-4A_delta(t))dt.
                                                        (MRA20)

Set `h=delta` and let `delta` tend to zero. The substitution
`t=delta r` and dominated convergence yield

    lim [S_C/delta-partial_h r_C^(delta)(delta)]
       =c^2 int_0^infinity e^(-r)(1-r)
                    [a_-1_(r<1)+a_+1_(r>=1)]dr
       =c^2(a_--a_+)/e >0.                        (MRA21)

Both rates stay in one fixed ellipticity interval. Physical time has
not been hidden, both refits have been retained, and the finite cap is
exact. This disproves a generic `O(h)` bound for the residual in MRA8
based solely on bounded time-measurable rates and the formal word
"second increment."

This example does NOT have a vanishing original fixed-horizon native
budget, does not use the genuine kinetic copy, and its deterministic
birth is not HSA's first product source. It therefore does not rule out
a bound using those additional premises. Its purpose is to isolate
what must be proved instead of assuming a second generator derivative
is uniformly controlled.

## 5. Consequence for the current search

There are now three distinct exact objects:

- the full actual scale energy in RSE, which is paid by the native
  terminal risk;
- the two copied refits in MRA4--5, with opposite signs and different
  receiving priors;
- the second PRIOR increment MRA17, acting on a bounded copy-variance
  field, after the native posterior changes are separated.

The next mathematical action is to estimate MRA17 using the actual
product birth and common-profile transport, or to construct a different
signed potential whose derivative contains it with the required sign.
No target theorem, no copied monotonicity, and no uniform second-order
estimate is claimed.

## Frozen dependencies

- RSE, `complete_resolvent_scale_markov_and_posterior_energy.md`,
  blob `efc2329ebdb49d3d6bd016154da3709ecf9ffa05`.
- HSA v2, `hidden_first_source_age_resolvent_and_exact_faces.md`,
  blob `f217602b466765f49bdaad921292c9c1f033e22b`.
- EBT, `exponential_source_posterior_receiving_trace.md`,
  blob `1dd8b14c7c326386d61b02519ead8a9cdb0bb2b7`.
- EAE, `exponential_age_observed_entropy_and_birth_square.md`,
  blob `fcf4498fe632050a10d1211475ba115b0be10b3e`.
- IBR, `immutable_spatial_birth_relabel_and_actual_resolvent.md`,
  blob `f666e8fc893bb26015b7d242f41ad13562bd32de`.

ECS's constant-row copied source action is complementary: it showed a
first-order copied source term at fixed mean age. MRA keeps the new
mean-age derivative and identifies the exact residual after combining
the two. The stated diagnostics concern different assertions.
