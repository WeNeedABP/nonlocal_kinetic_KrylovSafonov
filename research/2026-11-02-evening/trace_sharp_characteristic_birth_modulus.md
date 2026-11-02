# A sharp free-characteristic modulus on every actual source birth

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary derivation; independent audit requested.
This pays FCM's explicit transport-modulus premise on its actual birth
measures. Its free-source overlap constant still does not close the target.

Dependencies: the unchanged MRP/EPM actual law and original continuous U;
the sharp same-time modulus; EBR3's conditional stable maximal tail, whose
short proof is repeated below; and the actual annular birth measures in
`entropy_free_source_common_minorant.md`, frozen
`9159df613c7240d9859af02c64aac94d795b8240`.

## BCM1. Assumptions and actual-stop statement

Let Z=(X,V) be one actual law on [0,T] with X'=V, no continuous velocity
martingale, zero symmetric-truncation drift, and a predictable increment-even
row bounded above by Lambda |w|^(-d-sigma), 0<sigma<2. Let U be deterministic
and continuous, with M_t=U(t,Z_t) a true uniformly integrable martingale in
the actual filtration. Assume its exact same-time bound is

 |U(t,x,v)-U(t,y,w)|
   <=exp(C0 alpha)(|v-w|+|x-y|^(1/(1+sigma)))^alpha.

Choose once beta in (0,min(1,sigma)) and 0<alpha<=beta. All actual stops
below include the real postjump state, any retained initial label and
honest source-mark randomization. No conditional process from unsupported
phase points is introduced.

For any one bounded actual stopping time tau, outside one null set,

 |U(tau+h,X_tau+h V_tau,V_tau)-U(tau,X_tau,V_tau)|
         <=exp(C1 alpha) h^(alpha/sigma)              (BCM1)

SIMULTANEOUSLY for every 0<h<=T-tau. The constant C1 depends only on
C0,d,sigma,Lambda and the fixed beta. It does not depend on the starting
velocity, label, actual row oscillation, alpha, or choice of source stop.

## BCM2. Conditional increment moments preserve the sharp prefactor

Condition on F_tau and work for a deterministic h with tau+h<=T. Split
the velocity increments at R/2. The conditional expected number of larger
jumps is at most C Lambda h R^-sigma. The smaller centered martingale has
conditional bracket at most C Lambda h R^(2-sigma); the drift correction
vanishes by increment evenness. Conditional L2 Doob therefore gives

 P(sup_(0<=s<=h)|V_(tau+s)-V_tau|>R | F_tau)
                  <=min(1,C Lambda h R^-sigma).      (BCM2)

For every fixed q in (0,sigma), integrating this tail proves

 E[sup_(0<=s<=h)|V_(tau+s)-V_tau|^q | F_tau]
                         <=C_q h^(q/sigma).         (BCM3)

No critical stable moment or first velocity moment is used. Pathwise,

 |X_(tau+h)-X_tau-h V_tau|
        <=h sup_(0<=s<=h)|V_(tau+s)-V_tau|.

Apply BCM3 at q=beta and q=beta/(1+sigma). Since beta<1, the beta power
of the sum in the kinetic metric is bounded by the sum of beta powers.
Both contributions have the SAME power h^(beta/sigma). Thus

 E[d_k(Z_(tau+h),(X_tau+hV_tau,V_tau))^beta | F_tau]
                              <=C_beta h^(beta/sigma). (BCM4)

The free comparison value U(tau+h,X_tau+hV_tau,V_tau) is F_tau-measurable.
Optional sampling and the same-time sharp modulus give

 |U(tau,Z_tau)-U(tau+h,X_tau+hV_tau,V_tau)|
   <=exp(C0 alpha)
       E[d_k(Z_(tau+h),free_h Z_tau)^alpha | F_tau]
   <=exp(C0 alpha) C_beta^(alpha/beta) h^(alpha/sigma).

The last step is conditional Jensen. In particular the constant is of
the crucial form exp(C1 alpha), not an alpha-independent multiplicative
constant larger than one. This proves BCM1 for each fixed h.

## BCM3. Random coupled later-birth times are legitimate

For rational h>0 apply the preceding proof on {tau<=T-h}; one can use the
bounded stopping time (tau+h) wedge T before restriction. Intersect the
countably many resulting probability-one events. Continuity of U along
the deterministic free characteristic extends the inequality to EVERY
real h in (0,T-tau], including the endpoint by a limit.

This all-h statement is needed before choosing a later time from another
coupled birth measure. Separate deterministic-h almost-sure statements
without a common null set would not suffice.

For one finite annular source, enumerate its actual birth stops. Apply
BCM1 at each and take another countable intersection. Hence BCM1 holds
on the actual birth measure outside a null submeasure, simultaneously for
every later time up to T. Increasing annular exhaustion gives the same
conclusion for countably many genuine finite source categories when needed.
It is not a universal transition-kernel assertion outside these supports.

## BCM4. The FCM birth coupling now has a checked sharp modulus

Use FCM's coupling of opposite-label actual births with the same free
output (x-tv,v). For each pair, the earlier birth and later birth satisfy
the exact free-characteristic relation, with the same postvelocity.
Apply the all-h BCM1 statement at the earlier actual birth. Null birth
submeasures remain null after the FCM RN restriction and disintegration.
Therefore its deterministic comparison has the proved bound

 |U(t_1,x_1,v)-U(t_0,x_0,v)|
           <=exp(C1 alpha)|t_1-t_0|^(alpha/sigma).     (BCM5)

In FCM's first rectangle this gives

 e_0+e_1>=m_*[1-exp(C1 alpha)T^(alpha/sigma)].

In its fixed-window compact-position version, M=D+RT and v_* is large,
so it gives the stronger checked form

 e_0+e_1>=m_*^long
       [1-exp(C1 alpha)(2M/v_*)^(alpha/sigma)].       (BCM6)

The actual unnormalized source errors e_i and masses retain FCM's exact
definitions. Clipping has not replaced the martingale U. No actual future
law is identified with a free-flight density or its overlap.

If d_*=(1/sigma)log(v_*/(2M))-C1>0 and alpha d_*<=1, the right side of
BCM6 is at least m_*^long alpha d_*/2. The guaranteed coefficient is of
order v_*^-sigma log v_*, which tends to zero as v_* increases. An arbitrary
O(alpha) source-fidelity estimate is therefore still insufficient to force
a contradiction by merely sending this velocity parameter to infinity.
The gain is a paid actual-birth transport interface, not target closure.
