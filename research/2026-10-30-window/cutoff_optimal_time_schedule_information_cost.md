# Optimal deterministic cutoff scheduling does not close the paid information bounds

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: exact variational calculation and a limitation of the currently
proved estimates. This is not an impossibility theorem for a better
field-selected scalar comparison.

Sources: SGM, cutoff_kinetic_scale_gaussian_comparison.md,
6980ce4e8cde88f6e69b307609f688544cbc0020, with independent audit
5774f870df43ffdec8f8aa985b362e680390a9a2; DLS,
cutoff_downward_scalarization_linear_rate.md; CGC,
cutoff_scalar_gaussian_coupling_information_gate.md,
fe3e82a7093c4f980454328660985c64c3699ccb.

## DCO1. Time-dependent cutoffs are legitimate finite-rate row changes

Fix a finite horizon T, a Gaussian observation scale h>0, and set
tau=T-t. Start from an existing TSC law Q with actual even row
lambda_*<=k<=Lambda_* and the paid sharp-field source budgets.
Let c=lambda_*. For a deterministic measurable delta(tau)>0, change
the row to c on |w|>delta(tau), leaving smaller marks unchanged.

It is enough that

    H=integral_0^T delta(tau)^(-sigma)dtau<infinity.     (DCO1.1)

The changed actual point process then has finite total expected rate.
The positive likelihood is a true martingale and, because every jump
ratio is at most one,

    Z_T<=exp(C H) pathwise.                            (DCO1.2)

There need not be a positive lower bound for the cutoff over the whole
time interval; integrability of its total rate is what is used.
Its initial tagged law is preserved. Evenness gives zero finite
symmetric-truncation drift correction.

DLS's nonnegative budgets transfer with the factor exp(C H). Its
pathwise full-curvature bound also pays the new one-field source for
this time-dependent set of marks. Thus the original classifier
transfer gives an explicit bound of the same form as before,

    Risk_P(exp(-s))<=C exp(C H)[ell(s)/s]^theta0.         (DCO1.3)

This retains only paid estimates. It does not assume better source
behavior from a change in the cutoff schedule.

## DCO2. The Gaussian comparison cost for a schedule

Put p=2-sigma in (0,2), and define the scalar backward Hessian envelope

    a_h(tau)=tau^2 min(h^(-2),tau^(-2-2/sigma)).

SGM's exact Duhamel proof now gives the Gaussian-observed scalar
comparison error bounded by C E, where

    E=integral_0^T a_h(tau)delta(tau)^p dtau.             (DCO2.1)

The same statement retains the initial bit. This is a terminal comparison;
an occupation estimate can integrate the corresponding terminal-time
bounds, but a different schedule for each terminal time does not define
one simultaneously changed law without a separate construction.

Set

    A_h(T)=integral_0^T a_h(tau)^(sigma/2)dtau.

For tau_h=h^(sigma/(1+sigma)), direct integration gives

    A_h(T)=T^(sigma+1)/[(sigma+1)h^sigma],  T<=tau_h,

    A_h(T)=1/(sigma+1)+log(T/tau_h),        T>=tau_h.     (DCO2.2)

For fixed T>0 and h=exp(-s), this is asymptotic to
sigma s/(1+sigma). Thus the relevant all-scale clock is logarithmic
in observation resolution.

## DCO3. Exact optimization of the two paid budgets

The identity

    a_h^(sigma/2)
       =(a_h delta^p)^(sigma/2)
                         (delta^(-sigma))^(p/2)

and Holder's inequality with conjugate exponents 2/sigma and 2/p give

    A_h(T)<=E^(sigma/2) H^(p/2).

Therefore every schedule satisfies

    E>=A_h(T)^(2/sigma) H^(-p/sigma).                  (DCO3.1)

This is SHARP for these envelope functionals. Equality is attained,
up to its irrelevant value at tau=0, by

    delta(tau)=b a_h(tau)^(-1/2),       b>0.

Indeed H=b^(-sigma)A_h and E=b^p A_h. The cutoff is proportional to
h/tau in the final very short layer and to tau^(1/sigma) before that
layer. Its infinite endpoint value means no replacement at that one
instant; its changed total rate remains finite.

Consequently to make the paid comparison error E at most a fixed
epsilon>0 requires

    H>=A_h(T)^(2/p) epsilon^(-sigma/p).                 (DCO3.2)

For h=exp(-s), the necessary budget grows as s^(2/(2-sigma)).
To make E tend to zero, H/A_h(T)^(2/p) must tend to infinity.

On the other hand, making the explicit classifier upper bound
(DCO1.3) tend to zero requires H=O(log s), and more precisely an
upper coefficient below the logarithmic decay coefficient of the
classifier. Combining H=O(log s) with (DCO3.1) gives a diverging
comparison envelope. The two currently paid upper bounds cannot
be made small by a deterministic time-varying cutoff.

This improves the description of the obstruction over a fixed
cutoff: the optimally scheduled likelihood exponent is polynomial
in s, rather than exponential in s. It is still much larger than
the logarithmic budget affordable by the existing classifier.

## DCO4. Deterministic soft retention has the same optimal small-error regime

The same calculation is not an artifact of requiring a sharp mark
cutoff. Consider a deterministic even retention 0<=r(tau,w)<=1 and
the downward blend

    k^P=c+r(tau,w)[k^Q-c].

An absolute likelihood-rate envelope is

    H_soft=integral_0^T integral [1-r(tau,w)]nu(dw)dtau.

A bounded Gaussian backward test and its Hessian give, after absorbing
fixed constants, the absolute comparison envelope

    G_soft=integral_0^T integral
           r(tau,w) min(1,a_h(tau)|w|^2)nu(dw)dtau.     (DCO4.1)

These are worst-case envelopes using only the stable contrast. The
actual field or row may permit a better estimate, which is not
excluded by the calculation.

For a Lagrange multiplier 0<eta<1, pointwise minimization of
G_soft+eta H_soft chooses

    r=1 when a_h(tau)|w|^2<eta,
    r=0 when a_h(tau)|w|^2>eta.                         (DCO4.2)

Thus the optimizer is again a time-dependent hard cutoff
delta(tau)=sqrt(eta/a_h(tau)). With S_d=|S^(d-1)|,

    H_soft=(S_d/sigma) eta^(-sigma/2) A_h(T),
    G_soft=(S_d/p) eta^(p/2) A_h(T).                   (DCO4.3)

The pointwise variational inequality proves optimality among all
measurable soft retentions at the corresponding budget. Eliminating
eta gives the same power law

    G_min(H)=C_(d,sigma) A_h(T)^(2/sigma) H^(-p/sigma)

whenever H is above the threshold (S_d/sigma)A_h(T).
That is necessarily the relevant regime if A_h(T)->infinity and one
wants G_min(H)->0. At smaller budgets the optimum may spend only part
of the region where the capped gain is one; this cannot achieve
vanishing G when A_h diverges.

Predictable randomness does not improve this POINTWISE envelope
optimization under the same pathwise rate constraint: the minimizing
threshold depends only on a_h and the multiplier. A genuinely
field-selected signed estimate could improve the actual generator
action without obeying the absolute envelope (DCO4.1); that possibility
is not treated here.

## DCO5. Exact continuation point

A proof based on finite downward scalarization, the current logarithmic
OLU classifier rate, and absolute scalar Gaussian Duhamel errors needs
a new ingredient. Optimizing deterministic hard or soft cutoffs is not
enough, even though all those row changes are legitimate actual laws.

The remaining useful possibilities include a signed/common-field
generator estimate, a much stronger tag modulus, or an unsmoothed
spatial occupation overlap argument using structure absent from the
endpoint envelope. No full-target obstruction or counterexample is
claimed by this variational calculation.
