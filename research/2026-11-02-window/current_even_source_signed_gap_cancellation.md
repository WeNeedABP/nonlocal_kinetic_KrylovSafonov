# Even source marks cancel the recent fixed-gap signed tag current

Date: 2026-11-02. Author: /root/signed_current.
Status: proved consequence of USP's actual all-row source trace in its
fixed positive-q density localization. This is an actual SIGNED current
calculation, not an absolute crossing-count estimate. Independent audit
requested. It does not cover zero-gap currents or q=0 source births.

## SCC1. One true source and one fixed pre-source localization

Use USP's scalar bounded-jump H6 whole-graph law on [0,T], with its
actual genuine constant annular category. Write its finite even mark
intensity as gamma(dw), supported on

                         r_0<=|w|<=r_1,

where r_0>0. Fix a retained birth interval I compactly inside (0,T).
Select births by a PREDICTABLE pre-source indicator E_tau satisfying
the fixed USP10 localization:

 q(tau,R_tau)>=c_0>0, |V_(tau-)|<=B_0,
 nu_tau^(4)([X_tau-r,X_tau+r])<=L r for every r>0.   (SCC1)

Additional compact base/rank localization may be included. The selection
must not depend on the new source mark or on its future. In particular
the actual mark compensation still integrates against the SAME even
gamma. No positive-q exhaustion uniform in c_0,L is asserted.

Let chi be a fixed bounded continuous EVEN function, zero on
|z|<=delta for some delta>0, and equal to one throughout the source
annulus. Take 0<=chi<=1. The function k_chi(z)=chi(z)/z, with value
zero at z=0, is bounded, continuous and odd.

Let phi(t,r) be a fixed bounded continuous test on the buffered
time/rank strip. All rank variables below are those of this actual law.

## SCC2. The actual source-created oriented clock

For one source tau, put W_s=V_s-V'_s for an independent actual partner
and define the signed clock through age a by

 J_(tau,a)(phi)
   =E'[sum_(tau<s<=min(tau+a,T), transverse meetings)
          |W_s| k_chi(W_s) phi(s,R_s) | first path]. (SCC2)

This is absolutely integrable at the fixed cutoff: its variation is
at most ||phi||infinity/delta times the positive weighted clock.
It is the oriented crossing sign on the region where chi=1, with
the actual source continuation retained.

USP12, applied to the bounded continuous pair test k_chi(v-v'), gives
on the selected source cohort

  a^(-1) J_(tau,a)(1) -> w/q(tau,R_tau)              (SCC3)

in finite source-Palm Lr for every finite r. To insert phi, use
continuity of the actual rank path and of phi:
sup_(s in [tau,tau+a])|phi(s,R_s)-phi(tau,R_tau)| tends to zero
in source probability. USP11 makes K_W(tau,a)/a uniformly integrable
in every finite power, so multiplication by that modulus preserves
L1 convergence. Thus

 a^(-1) J_(tau,a)(phi)
       ->phi(tau,R_tau) w/q(tau,R_tau)             (SCC4)

in the summed finite source-Palm L1 sense. This step keeps the
receiving test fixed and continuous. It is not a trace theorem for
an h-dependent posterior entropy derivative.

Define the signed age cumulative and its positive variation bound

 F_phi(a)=E sum_(tau in I) E_tau J_(tau,a)(phi),

 V_phi(a)=E sum_(tau in I) E_tau E' sum_(early meetings)
                         |W_s| |k_chi(W_s) phi(s,R_s)|.

The associated signed measure dF_phi is dominated by dV_phi, and
USP11 yields V_phi(a)<=C_phi a at small ages. Both cumulative
functions have finite total variation on the fixed horizon and no
atom at age zero.

## SCC3. Evenness removes the leading signed response

After SCC4 has reduced the limit to PRE-source variables and the
true mark, actual source compensation gives

 lim_(a->0) F_phi(a)/a
  =integral_I E[ E_t phi(t,R_t)/q(t,R_t)]dt
                                     integral w gamma(dw)
  =0.                                             (SCC5)

The bounded-below q and finite retained source measure pay this
integral. The zero is the genuine even-mark cancellation; neither
the partner nor the future is replaced by a synthetic independent
continuation. Therefore

                  F_phi(a)=o(a),
                  V_phi(a)<=C_phi a.              (SCC6)

Without the cutoff, SCC2 would involve an unweighted count near W=0.
USP's weighted trace alone does not justify removing that cutoff.

## SCC4. Exact exchange symmetry identifies the tag secant

For any nonnegative age kernel k, form the actual retained-birth tag

       B_k^E(t)=sum_(tau in I, tau<=t) E_tau k(t-tau).

It is a history tag on the same path. No source equation for an
artificial future truncation is being asserted. Let Lambda be WCP's
full symmetric pair pressure, with normalization

                    Lambda=(1/2) E sum |W| delta_meeting.

At each meeting the two rank coordinates agree. Exchange of the two
independent paths reverses W and swaps the two tags. Since chi is
even, the two terms in their signed difference add, giving exactly

 integral phi(t,r) chi(v-v')
              [B_k^E-B_k^(E prime)]/(v-v') dLambda
                       =integral_0^T k(a)dF_phi(a). (SCC7)

There is NO extra factor two: the two orientations cancel the factor
one half in Lambda. Absolute integrability at fixed cutoff follows
from the corresponding V_phi integral.

At positive physical observation the same secant normalization is
integral (T-T')/(v-v') dlambda=j_T/D. Thus SCC7 identifies a genuine
fixed-gap portion of the uncentered tagged rank flux. It is not the
centered affine interpolant of CTI/SCP.

## SCC5. Exponential and logarithmic ages retain both faces

First take k_h(a)=h^(-1)exp(-a/h). Stieltjes integration by parts gives

 integral_0^T k_h(a)dF_phi(a)
  =h^(-1)e^(-T/h)F_phi(T)
           +h^(-2)integral_0^T e^(-a/h)F_phi(a)da. (SCC8)

The age-zero face vanishes because F_phi(0)=0. The displayed terminal
face is retained. SCC6 makes the second term tend to zero: on small
ages use |F_phi(a)|<=epsilon a, then use exponential decay on the
fixed older ages. The same argument with V_phi gives a uniform finite
variation bound for the cutoff signed flux. Therefore

 integral phi chi (B_h^E-B_h^(E prime))/(v-v') dLambda ->0,  (SCC9)

while its total variation is bounded independently of h for this fixed
source localization and cutoff.

For the actual logarithmic age kernel

 k_[h](a)=[exp(-a)-exp(-a/h)]/[a log(1/h)],

the exact Stieltjes formula is

 integral_0^T k_[h](a)dF_phi(a)
   =k_[h](T)F_phi(T)-integral_0^T k_[h]'(a)F_phi(a)da. (SCC10)

Use the inherited positive bound

 -k_[h]'(a)<=C/[log(1/h)(a+h)^2]

on this fixed horizon. The young ages a<h contribute o(1/log(1/h)).
On h<a<a_0, write F_phi(a)=a epsilon_phi(a), where epsilon_phi(a)
tends to zero; its logarithmic Cesaro mean tends to zero. Older ages
and the terminal face are O(1/log(1/h)). Hence the logarithmic-age
counterpart of SCC9 also tends to zero, with a uniform variation bound.

All births in these identities are the retained actual births in I.
Contributions of another birth interval or of initial labels require
their own endpoint/tail accounting. They have not been silently
discarded.

## SCC6. Exact advance and remaining limit

This gives a signed, chronological cancellation for the fixed-gap
actual recent tag current, on every fixed positive-q density source
cohort. It uses all-row USP, not a proper CIE or rank-BV premise, and
is valid before or after choosing the extreme replacement law of EAF.

The remaining current includes source births with q=0 and the region
of arbitrarily small receiving velocity gaps. Even on the retained
cohort, convergence against fixed continuous phi does not permit the
rough, h-dependent receiving test partial_r log(1+a_h). Neither a
uniform source-localization exhaustion nor a nonlinear entropy chain
rule is supplied by SCC9. These are the precise additional steps
needed before using the cancellation to close the base entropy gate.

Supporting sources: USP, `rank_universal_source_partner_trace.md`,
42a8c441e5b8e73feb33b6a87755a346c0851abc, especially USP10--12;
WCP/HLS for actual marked symmetric pressure; ASP for the unit births;
SCP for the actual logarithmic-age kernel and endpoint convention.
