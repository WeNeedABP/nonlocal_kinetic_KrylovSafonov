# Future sampling of the actual IRA kernel preserves its native fine budget

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **FOK**, version 1.
Status: proved observation construction, exact current, and calibration
identity; independent audit requested. No signed current closure.

A positive average of FUTURE observations along the same original
physical law has a useful uniform property: its output mass at a current
parent is bounded by the same sender ground g, and its displacement
from that CURRENT parent position is still of order tau. Thus it retains
the original sharp-decoder fine budget without a fine-floor factor.
Its exact current contains a positive cross-prior loss. The construction
does not delete that term or establish a new communication theorem.

## 1. Exact original law and full future observation kernel

Use the actual conservative original even law q and original first-product
population M_t from IRA, with its true immutable bit and birth source.
The law in this note is ORIGINAL q, not the natural g-transformed law.
Let P^q_(t,s) denote its full transition, including every physical mark.

Fix T, a positive fine floor tau_f, and t_b=T-tau_f. For
t<=s<=t_b put tau_s=T-s and z_s=log(tau_*/tau_s). Let H_T(s,z;f)
be the output density of the COMPLETE original IRA observation from a
single parent z=(x,v), including its sender g:

    H_T(s,x,v;f)
      =g(v)/z_s int K_(A tau_s)(y) k(v+y)
            phi_epsilon(f-x-tau_s(v+y))dy.             (FOK1)

Here k is the original soft exponential terminal weight, A is fixed,
and the positive Gaussian epsilon is fixed along the characteristic.
The output weight is h=1 as justified in RFM. Keeping the original
bounded h only changes the same estimates by its known compact lower
bound; no reference age, future sample time, or original birth is
revealed to the predictor. Every reference age from A tau_s to infinity
and every reference velocity are retained.

Let kappa_T(s)>=0 be a deterministic measurable hazard, bounded on
each fixed positive prefix. Its future sampling law, INCLUDING the
true terminal atom, is

    rho_t(ds)=kappa_T(s) exp[-int_t^s kappa_T(r)dr]ds
          +exp[-int_t^t_b kappa_T(r)dr]delta_(t_b)(ds). (FOK2)

This is a probability measure. Define the new output kernel

    Z_T(t,z;f)=int_[t,t_b] P^q_(t,s)H_T(s,.,f)(z)
                                                       rho_t(ds). (FOK3)

The future continuation starts at the CURRENT parent. It does not
insert any first-source births occurring after t. A bit attached to
that parent remains unchanged under the whole continuation.

The colored output densities and their own posterior are

    tilde p_i(T,tau,f)=int Z_T(t,z;f)M_(t,i)(dz),
    tilde p=tilde p_0+tilde p_1,
    tilde u=tilde p_1/tilde p,
    tilde R=int tilde p tilde u(1-tilde u)df.           (FOK4)

Zero mass uses the usual zero convention. This is a genuine positive
observation of the current original parent law, with an additional
unrevealed actual future path and sampling time.

## 2. The mass bound uses the ORIGINAL-to-natural ground correctly

IRA5 gives, pointwise at each future state,

    int H_T(s,z;f)df<=C g(v).                           (FOK5)

For the full original even law, the exact native ground potential
satisfies |L_q g/g|<=C. Its positive Feynman--Kac identity, or Dynkin
and Gronwall, therefore gives

    P^q_(t,s)g(v)<=exp[C(s-t)]g(v).                    (FOK6)

Consequently

    int Z_T(t,x,v;f)df<=C_H g(v),                      (FOK7)

uniformly in the hazard, its terminal atom, tau_f, epsilon, T, and
the native index. In particular this estimate has no factor inverse
to the probability of a selected future event. The endpoint g is
inside the ORIGINAL transition in FOK3; it has not been silently
treated as a conserved mass under that law.

For the original sharp spatial decoder theta_j(t,x), FOK7 yields

    sum_i int |theta_j(t,X)-i|Z_T(t,X,V;f)
                                      dM_(t,i)df
       <=C int g(V)|theta_j(t,X)-I|dM_t.               (FOK8)

Thus its ordinary integrated error stays LINEAR in the same native
d_j, with a constant independent of the future sampling rule.

## 3. Full output tails and displacement from the current parent

Choose 0<p<min(1,sigma). The original first-product cohorts have
uniform p-moments of V and X, and their full original continuations
have uniform maximal velocity p-moments on the fixed horizon. This
is PME4's per-cohort small-martingale/large-jump argument.

For t<=s<=t_b one has s-t<=tau=T-t. Hence

    E_(M_t) sup_(t<=s<=t_b)|X_s-X_t|^p<=C tau^p.        (FOK9)

The constant includes the fixed population mass and moment bounds.
This follows from |int_t^s V_r dr|^p<=tau^p sup|V_r|^p; no first
velocity moment is needed.

Under FOK1 at time s, the displayed output is
F=X_s+tau_s W_s+epsilon Z_G. The complete k-weighted reference
moment estimate IRA5 holds for |W_s|^p k(W_s), as well as k.
Using tau_s<=tau, FOK5, FOK9, and the Gaussian moment gives

    E_(M_t) int Z_T(t,Z_t;f)|f-X_t|^p df
                          <=C_p(tau^p+epsilon^p).      (FOK10)

The bound is uniform over every probability mixture FOK2. The
factor g(V_s)<=1 is harmless in the physical displacement term;
the other terms use the exact complete reference convolution.
Every physical and output tail remains present.

FOK8 and FOK10 are exactly the two quantitative inputs to IRA's
same-parent sharp-decoder layer cake. Therefore

    int_(z_0)^M int_T tilde R(T,tau_*exp(-z))dT dz
                                  <=C_fine+o_j(1)      (FOK11)

for the same fixed finite native fine ranges, epsilon below their
fine observation floor, and M<=c_f/alpha. The constant is independent
of the hazard and tau_f. The current parent's physical time t is
used in theta_j(t,.); no modulus is transferred to a Bellman field
or to a future classifier.

The original SAME-field ordinary value comparison also transfers
through FOK7 whenever it is evaluated at the current parent. Thus
one may compare its conditional variance to tilde R with the original
linear value budget, retaining the usual finite logarithmic range.
This does not assign a new equation to a future-selected field.

## 4. Genuine coarse source floor and the role of the hazard

The following explicit condition suffices for a source floor. On
IRA's retained structural birth strip, where tau=T-s_birth lies in
one fixed compact subinterval of (0,H), suppose

    rho_(s_birth){s: T-s>=c_0 tau}>=eta_0>0             (FOK12)

for fixed 0<c_0<1. Restrict the literal initial receiver to one
fixed velocity ball of positive r_0 mass, as in IRA8. The birth
positions are already in the retained compact set.

Uniform original stable moment bounds give a fixed phase ball
containing a structural positive fraction of each such future law,
uniformly at every s in FOK12. On that phase ball, a fixed output
ball, |Z_G|<=1, and the reference ages tau_s>=c_0 tau, the kernel
in FOK1 has a positive structural lower bound. One may restrict its
independent stable reference age to the same compact interval above
H used in IRA8. Integrating the positive future laws and their
FOK12 mass gives a lower output-kernel bound times eta_0.

The SAME retained two-color first-source estimate that proves IRA's
predictor-uniform source floor therefore proves

    int_(retained T,birth strip) S_tilde d tau dT
                                        >=c_src eta_0, (FOK13)

for the literal loss of ANY chosen common output predictor. No
propagated phase density theorem is used. In particular no future
survival or velocity-tail conditioning has been introduced.

For the critical hazard

    kappa_T(s)=c/[(T-s)log(tau_*/(T-s))],   c>0 fixed,  (FOK14)

and tau_f<c_0 tau, the mass in FOK12 is exactly

    1-[z(tau)/z(c_0 tau)]^c.                           (FOK15)

It has a positive structural lower bound on the fixed birth strip.
This bound depends on c and tends to zero with c. It must NOT be
treated as independent of a subsequently vanishing hazard parameter.
The terminal atom in FOK2 is still present and has mass
[z(tau)/z(tau_f)]^c.

## 5. Exact kernel and Brier currents, with every source and atom

The standard backward resolvent equation for FOK3 is

    D_q Z_T=kappa_T(t)(Z_T-H_T(t)),
    Z_T(t_b,z;f)=H_T(t_b,z;f),                          (FOK16)

where D_q=partial_t+v.grad_x+L_q is the full original operator.
There is no kappa' term: the derivative of the lower limit and
survival factor in FOK2 gives precisely FOK16. The displayed
terminal condition is the actual atom, not a discarded endpoint.

At each fixed positive prefix, kernel-L1 bounds, the full paired-small
and finite-large original action, and the smooth fixed-native-stage
law justify the weak forward calculation. Inserting FOK16 into the
original source identity gives the L1 output equation

    partial_t tilde p_i
       =kappa_T(t)(tilde p_i-p_i)+s_tilde_i,            (FOK17)

where p_i is the ORIGINAL instantaneous IRA output density at (T,tau),
and s_tilde_i is the literal ORIGINAL birth source tested with Z_T.
The future average does not include new births after its starting
parent, which is why that source appears exactly once in FOK17.

The bounded-gradient perspective chain rule then gives, in reverse
time tau=T-t,

    partial_tau tilde R
      =kappa[Loss_p(tilde u)-tilde R]-S_tilde
      =kappa[R-tilde R+C(p|tilde p)]-S_tilde,           (FOK18)

    C(p|tilde p)=int p(f)|u(f)-tilde u(f)|^2df>=0,
    Loss_p(tilde u)=sum_i int p_i|i-tilde u|^2df.

The cross-prior calibration has a PLUS sign. Bayes optimality supplies
Loss_p(tilde u)>=R, so it is invalid to discard it for an upper current
bound. No physical row has been replaced by a conditional average.

For completeness, at fixed positive floors the colored output curves
are absolutely continuous in L1 by FOK17: kappa is bounded, both
observation masses are finite, and the true source mass is integrable.
The standard concavity sandwich proves the Brier chain rule including
one-color times. Initial zero mass has zero continuous risk and needs
no derivative of an undefined posterior.

## 6. Exact source-free Jensen excess and its finite fine budget

On a strip after every original first birth, M_tP^q_(t,s)=M_s.
Only on such a strip does FOK3 imply the simpler density mixture

    tilde p_i(t,f)=int_[t,t_b] p_i(s,f)rho_t(ds).        (FOK19)

Define the scalar future average and its Jensen excess by

    A_R(t)=int_[t,t_b] R(s)rho_t(ds),
    E(t)=tilde R(t)-A_R(t).

Conditional orthogonality gives the exact nonnegative identity

    E(t)=int_[t,t_b] int p_s(f)
                    |u_s(f)-tilde u_t(f)|^2 df rho_t(ds)>=0. (FOK20)

The terminal atom is included in both integrals. In particular
0<=E<=tilde R. The scalar resolvent obeys
partial_t A_R=kappa(A_R-R), whereas FOK18 gives

    partial_tau E=kappa[C(p|tilde p)-E],
    E(t_b)=0.                                        (FOK21)

For the critical hazard FOK14 and z=log(tau_*/tau), this becomes

    C(p|tilde p)=E-(z/c)partial_z E.                   (FOK22)

Therefore, on every source-free logarithmic interval [z_0,M],

    int_(z_0)^M C(p|tilde p)dz
      =(1+1/c)int_(z_0)^M E dz
             -[M E(M)-z_0 E(z_0)]/c
      <=(1+1/c)int_(z_0)^M tilde R dz+z_0 E(z_0)/c.    (FOK23)

At M=z(tau_f), the first terminal term is exactly zero. Equations
FOK11 and FOK23 give a UNIFORM FINITE fine integral of this specific
cross-prior refit, with c fixed. This is a new usable bound for the
particular future-sampled experiment. It is not a native-vanishing
error and not a pointwise comparison of the two posteriors.

## 7. The precise remaining issue

The construction supplies a genuine future-kernel observation with
unchanged-parent linear fidelity, a constant fine budget, a true coarse
source floor when FOK12 holds, and an exact calibration current. It
does not yet turn FOK18 into the needed upper inequality.

For example, multiplying the positive cross-loss by a critical current
weight still gives a finite term of the size of the fine budget in
FOK23, not a term tending to zero with d_j. Taking c small also shrinks
the only source floor proved in FOK15, while FOK23 carries 1/c. These
costs cannot be suppressed. A short future interval admits positive
likelihood comparisons only after its exact phase scores and terminal
weight motion are checked; KLP does not compare arbitrary fine Borel
outputs or imply that C(p|tilde p) vanishes.

There is also no claim that the future mixture's own posterior equals
a posterior at one moving physical time. FOK19--20 display the correct
mixture and its refit explicitly. Before the source-free strip the
literal source FOK17--18 remains the correct identity, and FOK19
cannot be used without subtracting future new births.

Exact inputs: IRA 7efbe8391d8029c7603886bca2c22c2c7f0bf4b5;
RFM 1951095a5668be709884e1e06e2d21cfcbed7d55;
PME 1f641d29c99f84b4187d8cc7f23164539dfb0820;
NLA a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
PRC-L v2 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049.
The older SFC e408d5a447d86aa2e26fb8b807dcd2c12fbe1967 and copied-resolvent
MRA 2e6bf3bf6cf8aa7730627a47fee37f1771f4f072 were read to distinguish
this ACTUAL future observation from an independent stable future copy
or a changed physical-arrival prior. No result from those notes is
silently enlarged here. The target remains unresolved.

