# Two-stage renewal: clock entropy, actual continuation, and a Cauchy test

Date: 2026-10-25. Author: /root/solution_overlap.
Status: complete auxiliary derivations, author checked; independent audit requested.
The full target remains unresolved. RCE1--4 give a conditional synchronization
theorem with an exact missing premise. RCE5--7 test that premise in a full-noise
additive Cauchy model, rather than deleting the original residual jumps.

## RCE1. A common phase marginal is not yet a common renewal state

Use elapsed backward time r from a fixed physical t_0; the physical time is
t_0-r. Let S_i<=b be a successful first-reset observation for label i=0,1.
The successful joint laws are subprobability measures

    mu_i(ds,dz) = zeta_i(dz) alpha_i(ds | z)

on [0,b] times the alive phase state space. Failed observations may be retained
as separate records and are not needed in this submeasure. Here z contains
position and the freshly reset velocity, but not s.

Suppose a finite measure m satisfies m<=zeta_0,zeta_1 and m(E)=kappa>0.
This is the kind of state-only information supplied by RRG in its stated
scope. Define the conditional clock cost

    H_c = integral m(dz) KL(alpha_0(.|z) || alpha_1(.|z)).  (RCE1.1)

Infinite KL is allowed and makes the bound below vacuous. No density in s
or z is required.

Then the joint clock-phase laws have common mass at least

    ||mu_0 wedge mu_1||
       >= kappa [1-sqrt(1-exp(-H_c/kappa))]
       >= (kappa/2) exp(-H_c/kappa).              (RCE1.2)

Proof: the probability measures
P_i=kappa^{-1}m(dz)alpha_i(ds|z) are dominated, after multiplication by kappa,
by mu_i. Their KL divergence is H_c/kappa. If A is their Hellinger affinity,
Jensen gives A>=exp[-KL(P_0||P_1)/2]. Cauchy--Schwarz applied to
|p_0-p_1|=|sqrt(p_0)-sqrt(p_1)|(sqrt(p_0)+sqrt(p_1)) gives
TV(P_0,P_1)<=sqrt(1-A^2), with TV in the convention sup_A|P_0(A)-P_1(A)|.
Their common mass is 1-TV. Finally 1-sqrt(1-u)>=u/2 for 0<=u<=1.
This proves the displayed inequalities, including singular-measure cases
by taking KL=+infinity when absolute continuity fails.

Thus a conditional clock entropy budget is sufficient; a bounded conditional
clock likelihood is not necessary.

## RCE2. Actual continuation to a common physical horizon is free once clocks match

Fix H>=b. From each observed (s,z), continue with one common specified actual
Markov rule to elapsed time H. It may retain all original state-dependent
jumps and add legitimate finite-rate resets. Let

    C_H((s,z),dy)

be its transition kernel into the terminal record space. If killed, this space
keeps the full exit time and receiving state, so the terminal value of a
bounded stopped classical test is a single function of y.

The continued sublaws are mu_i C_H. A common submeasure rho<=mu_0,mu_1
pushes forward to rho C_H with exactly the same mass. Therefore

    ||mu_0 C_H wedge mu_1 C_H|| >= ||mu_0 wedge mu_1||. (RCE2.1)

No clock likelihood or source error is charged in this step: the matched
input contains both the clock s and the phase state z. Arbitrary time
dependence of K is retained in C_H.

Conversely, equality of phase states at different s does not make the
continuation kernels equal. Replacing C_H((s,z),.) by a kernel depending
only on z is the unresolved synchronization step, not a Markov property.

There is one important capped-reset interface. If a continuation cap retains
its earlier likelihood level, then that level and its cap flag must be
included in z; they influence the future rule. To use only physical phase
z, restart the cap at the renewal observation with likelihood 1, using one
common future reset rule. The next section gives the exact cost of doing so.

## RCE3. Two capped stages have a bounded product likelihood

Assume an actual strong Markov reference law P with the ESO bounded-test
interface G_P f=b_f, |b_f|<=eta up to the comparison stop tau<=H.
At a stopping observation S, use one first-stage cap with likelihood bound
B_1, then restart a second cap from likelihood 1, with bound B_2, on the
remaining interval. Each cap is CLR's actual predictable finite addition;
all original jumps are retained in both stages.

On the P path space the total density is

    R_total = R^1_S R^2_(S,H),        0<=R_total<=B_1 B_2. (RCE3.1)

The second factor has conditional expectation 1 given F_S by the fresh
actual-law construction and bounded stopped-likelihood martingale property.
Thus R_total has mean 1 and defines the specified two-stage law Q.
The continuation cap is restarted, so its future rule given (S,Z_S) is common
to the labels when their original kernel and chosen future reset rule agree.

An observation described as "first added reset" must be implemented on a
compatible marked reference space. It is not legitimate to attach an
independent Poisson reset clock to P that produces no velocity jump there:
Q would jump at that clock while P would not, creating singular path laws.
One compatible construction marks every original jump by a fresh independent
uniform mark U. Under Q, declare it to be an added-channel jump when

    U <= j/(K+j)

while the addition is active. Its Q intensity is j; the complementary
intensity is K. Under the reference P the same tag has intensity
K j/(K+j)<=j. Hence the first tag is a stopping time under both laws, with
finite tag intensity. The current jump mark is conditionally uniform given
its pre-jump history and jump location: the marked-intensity multiplier is
independent of the current U. This does not assert independence of all marks
conditional on the complete unmarked future path; the future rule may depend
on previous tags. Original bounded-test optional stopping is valid for that S.
This is the marked version of the usual superposition decomposition, not
a deletion of residual original noise.

Let the initial f-value be within epsilon of 1 or 0, and put d=epsilon+eta H.
For any stopped endpoint theta<=H,

    E_Q[1-f(Z_(theta wedge tau))] <= B_1 B_2 d  (high),
    E_Q f(Z_(theta wedge tau))   <= B_1 B_2 d  (low). (RCE3.2)

This follows directly from original Dynkin and the bounded density. It
does not require applying a second square-root estimate to the first
stage's error.

The original carré-du-champ also retains a linear bound:

    E_Q integral_0^tau Gamma_P f dr
       <= B_1 B_2 E_P integral_0^tau Gamma_P f dr
       <= B_1 B_2 (2epsilon+3eta H)              (RCE3.3)

in both cases, using the larger of ESO's high/low constants. The first
inequality holds for this nonnegative, potentially unbounded path functional
by monotone truncation. No second moment of the energy is assumed.
Gamma_P still has the original lower stable bound and therefore suffices
for ESO's fiber comparison along Q occupations.

If RCE1 supplies joint renewal overlap and the common continuation is used,
the terminal common mass theta_* in RCE1.2 is at most the sum of the high/low
terminal gaps: on their common submeasure, (1-f)+f=1. Thus

    2 B_1 B_2 (epsilon+eta H)
       >= (kappa/2) exp(-H_c/kappa).             (RCE3.4)

A structural bound on H_c would close this concrete two-stage route. Such a
bound is not established for the full kernel class.

## RCE4. What one-sided actual Dynkin propagation really says

For the same actual comparison rule and deterministic s<r, write F(s,z) for
the backward test in elapsed coordinates. Conditional Dynkin gives

    F(s,z) = E_(s,z) F(r wedge tau,Z_(r wedge tau))
                         - E_(s,z) integral_s^(r wedge tau) b_f du. (RCE4.1)

The exact stopped-record subtraction is

    F(s,z)-F(r,z)
       = E_(s,z)[F(r wedge tau,Z_(r wedge tau))-F(r,z)]
                                             + O(eta(r-s)). (RCE4.2)

Here F(r,z) is the fixed comparison value whenever that point belongs to the
classical comparison region. If no killing can occur before r, the random
term reduces to E[F(r,Z_r)-F(r,z)]. No conditioning on survival is used to
discard an exit contribution.

The spatial/velocity increment term is not bounded by the source error.
Removing it would silently replace the actual continuation by holding the
phase state fixed. Near-extremal gap preservation controls F along actual
paths, not the temporal change at the fixed phase z. RCIc's conditional
temporal-variance term is exactly where this distinction remains relevant.

## RCE5. Full-noise Cauchy observation model

Take d=1 and sigma=1, with the constant admissible velocity kernel

    K(w)=1/(pi w^2),        lambda=Lambda=1/pi.

The velocity noise L is the standard symmetric Cauchy process,
E exp(i xi L_t)=exp(-t|xi|). The kinetic path starts at (x_i,0), where
x_0=0 and x_1=delta>0, and

    V_t=L_t,       X_t=x_i+integral_0^t L_r dr.

Add an independent rate-q reset clock S and a fresh velocity mark U with any
fixed bounded probability density h. Before its first reset, all original
Cauchy jumps remain. At S the post-reset phase is Y=(X_S,U).
For observation only on S<=T, the joint subdensity is exactly

    j_i(s,x,u)
      = q e^(-qs) p_(s^2/2)(x-x_i) h(u),   0<s<T,

    p_a(y)=a/[pi(y^2+a^2)].                      (RCE5.1)

Indeed the stochastic-integral characteristic function of
integral_0^s L_r dr=integral_0^s(s-r)dL_r is exp(-s^2|xi|/2).
No event suppressing original jumps is used.

This is a global additive model. It does not by itself assert the local
bounded-source/capping interface; those must be fitted separately before
using it in a target comparison.

## RCE6. Equal independent exponential clocks do not give bounded conditional ratios

Let zeta_i(x)=integral_0^T q e^(-qs)p_(s^2/2)(x-x_i)ds.
The fresh h(u) cancels from the conditional clock laws. Their density ratio is

    d alpha_0(.|x,u) / d alpha_1(.|x,u) (s)
       = [p_(s^2/2)(x)/p_(s^2/2)(x-delta)]
                                    [zeta_1(x)/zeta_0(x)]. (RCE6.1)

This ratio has infinite essential supremum, even though both unconditional
clocks are the same independent exponential and K is identical for both starts.

To verify it, take small s and x in [s^2,2s^2], so x<=delta/4. The first
density ratio is at least c delta^2 s^(-4). Also zeta_1(x) has a fixed positive
lower bound on x in [0,delta/4], obtained by integrating clock times in [T/2,T].
The change of variables r=sqrt(2x)y gives

    zeta_0(x)
      <= (q sqrt(2)/pi)x^(-1/2)
                         integral_0^infinity y^2/(1+y^4)dy
       = (q/2)x^(-1/2) <= q/(2s).               (RCE6.2)

Thus RCE6.1 is at least c' s^(-3) on a positive-measure wedge.
Swapping the starts gives an unbounded inverse ratio near x=delta.

The same issue survives restriction to the maximal common phase marginal
m(dx,du)=min(zeta_0,zeta_1)(x)h(u)dxdu: on the displayed wedge,
zeta_0(x)>=c/s while zeta_1(x) stays bounded, so m=zeta_1 h eventually.
Transplanting alpha_0 onto that part of label 1 still uses the unbounded
ratio in RCE6.1.

This refutes only an automatic bounded-clock-likelihood inference. It does
not refute clock entropy control or positive joint overlap.

## RCE7. In this same example entropy does synchronize clocks

For two Cauchy location densities with equal scale a, direct integration gives

    KL(p_a(. ) || p_a(. -delta))
        = log(1+delta^2/(4a^2)).                 (RCE7.1)

One check differentiates the integral in delta: partial fractions give
derivative 2delta/(delta^2+4a^2), and the value is zero at delta=0.
The differentiation is justified first on compact delta intervals by the
integrable rational derivative; integration in delta gives the formula.

Condition both joint reset observations on S<=T. They have the same clock
density q e^(-qs)/(1-e^(-qT)) and the same fresh velocity law. Their joint KL
is therefore

    D_T = q/(1-e^(-qT)) integral_0^T e^(-qs)
                                  log(1+delta^2/s^4) ds
        <= pi sqrt(2) q sqrt(delta)/(1-e^(-qT)). (RCE7.2)

For the bound substitute s=sqrt(delta)y, enlarge to (0,infinity), and use

    integral_0^infinity log(1+y^(-4))dy
       = 4 integral_0^infinity 1/(1+y^4)dy
       = pi sqrt(2),

where the first equality is integration by parts. Consequently the successful
joint clock-phase sublaws satisfy

    ||mu_0 wedge mu_1||
      >= (1-e^(-qT))[1-sqrt(1-exp(-D_T))].        (RCE7.3)

For fixed q,T this tends to the whole successful observation mass as
delta -> 0. Arbitrary identical actual continuation after matching (S,Y)
preserves this lower bound by RCE2, even if that later rule has rough
state-dependent coefficients.

Thus the two-stage protocol can work without bounded conditional clock
likelihoods. The unresolved full-class step is a counterpart of RCE7.2, or
some weaker positive conditional clock affinity, for the actual arbitrary
measurable kernels and the chosen local renewal observations. RCE6 warns
against imposing the stronger bounded-ratio claim without proof; RCE7 supplies
an exact retained-noise test case for the weaker entropy obligation.

