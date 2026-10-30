# Zero-temperature diagonal conversion returns the full discounted entropy

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete exact diagonal identity, independently reconstructed
in discussion with `/root` and `/root/bridge_intrinsic_energy`;
formal audit requested. This identifies the critical coefficient that
must be improved by a new estimate. It does not resolve the target.

Use RAC/RDG on the SAME extended space carrying the complete non-A
clock as a visible static label. Set the auxiliary future Gaussian
temperature theta to ZERO. The observation is then the fixed product
gamma_e in position and p_R in current velocity. Thus there is no
future Gaussian heat-loss edge. Keep e>0 and h>0 while deriving the
identities; positive entropy regularizations and finite jump truncations
may be used first. Every displayed source is from the same actual
A-Palm family.

## ZTD1. Notation and the terminal derivatives

Let m_s,n_s be the observed PHYSICAL whole/recent populations and
r_s=n_s/m_s. At s<t let m_s^t,n_s^t be their actual fixed-terminal
Doob populations under this SAME fixed observation. Their diagonal
values are m_s,n_s. TSC/NAC gives on the diagonal

    partial_t n_s^t|_(t=s)=(S_in(s)-n_s)/h,
    partial_t m_s^t|_(t=s)=S_old,in(s).                 (ZTD1)

Here S_in is the accepted-birth predictable incoming rate, and
S_old,in is the whole-population incoming flag rate. They are NOT
the receiving measures S_tr and S_all. Conditional on the non-A
clock, the same finite A compensator makes ZTD1 valid. The known
non-A atoms do not change the physical weights themselves.

Fix 1<p<=2 and write delta=p-1. Define

    H_p(s)=integral n_s^p m_s^(1-p),
    E_p(s,t)=integral (n_s^t)^p (m_s^t)^(1-p),

    B_in,p(s)=integral S_in r_s^(p-1),
    B_tr,p(s)=integral S_tr r_s^(p-1),
    O_in,p(s)=integral S_old,in r_s^p,
    O_tr,p(s)=integral S_all r_s^p.                      (ZTD2)

All these quantities retain the clock label until the final integral.
The derivatives of the perspective give exactly

    partial_t E_p(s,t)|_(t=s)
       =-(p/h)H_p(s)+(p/h)B_in,p(s)-delta O_in,p(s).     (ZTD3)

The factor of the discounted power is p, not p-1. Taking p close to
one does not make this coefficient small.

## ZTD2. Integrating terminal time exposes that same coefficient

Fix a physical interval [a,b] and put

    I_epsilon=(1/epsilon) integral_(a+epsilon)^b
                       [E_p(t,t)-E_p(t-epsilon,t)]dt.

There is the elementary exact decomposition

    E_p(t,t)-E_p(t-epsilon,t)
      =H_p(t)-H_p(t-epsilon)
           -integral_(t-epsilon)^t partial_r E_p(t-epsilon,r)dr.

The first term telescopes to the two physical endpoint strips. At
fixed positive regularization, the second term has the diagonal
limit ZTD3. Thus, after averaging the same clock label,

    lim_(epsilon->0) I_epsilon
       =H_p(b)-H_p(a)
            +(p/h)integral_a^b H_p(s)ds
            -(p/h)integral_a^b B_in,p(s)ds
            +delta integral_a^b O_in,p(s)ds.            (ZTD4)

The endpoint notation includes the clock average. Fixed deterministic
a,b are non-A atom times with probability zero; otherwise use the
appropriate one-sided traces. Bounded rates, the power cap, and PWH's
uniform terminal-weight estimates justify the fixed-parameter terminal
passage without any continuity assumption on the acceptance rate.
This does not assert a new estimate uniform in e for a differentiated
spatial current.

For the additional non-A future-remainder bridge current, there is a
useful stronger passage than the logarithmic entropy budget alone.
Apply FPB at exponent TWO and use the whole population m as reference.
On a terminal strip with K<=a_max epsilon/h,

    sum_bridges integral |J_R|^2/(q m)<=C K^2.

The old mass is at most two. Cauchy--Schwarz and RAC's bounded velocity
log score give total logarithmic current magnitude at most
`C_R K sqrt(S_strip)`. Since E S_strip<=C epsilon, its strip average
is at most `C_R sqrt(epsilon)/h`, which tends to zero at fixed h and
is uniform in the spatial observation width. For a fixed power p>1,
the extra factor in the velocity entropy test is bounded by
`C_p h^(1-p)`, so the analogous passage still tends to zero at fixed
h. Using only the weaker O(K) logarithmic energy would not establish
this vanishing after division by epsilon. The predictable bridge
terms pass by their summable q bounds and fixed-parameter continuity.

## ZTD3. The A cross terms cancel incoming sources exactly

Let C_A,p be the entropy production of the physical A collision
operator using the PREDICTABLE physical weights. Let C_0,p denote the
sum of the exact physical non-A entropy jumps. Its terms are genuine
endpoint differences, not a first-order Taylor approximation; the
fixed-observation SDK interpolation bounds their absolute sum.

The diagonal limit of the full fixed-terminal A state operator uses
POST weights. By the actual product formula its entropy production is

    P_A,p^diag
       =C_A,p+(p/h)(B_tr,p-B_in,p)
                             -delta(O_tr,p-O_in,p).      (ZTD5)

The first difference is the accepted birth's receiving-minus-incoming
term. The second is the analogous whole flag source term. Both must
remain before subtracting A production from the strip chronology.

Let P_R,p^physical be the power entropy production of the exact
rational transport flux:

    P_R,p^physical
       =p(p-1) integral r_s^(p-1)
                        (J_n-r_s J_m).grad_x log r_s.    (ZTD6)

At theta=0, RAC's chronology gives its strip average as the entropy
edge minus the non-A bridge contribution and minus A production.
Taking the fixed-parameter diagonal limit, then inserting ZTD4--5,
gives

    integral_a^b P_R,p^physical ds
       =H_p(b)-H_p(a)+(p/h)integral_a^b H_p ds
                         -(p/h)integral_a^b B_tr,p ds
                         +delta integral_a^b O_tr,p ds
                         -integral_a^b C_A,p ds-C_0,p.  (ZTD7)

The B_in terms have canceled, as have the O_in terms. Rearranging,

    integral_a^b H_p ds
       =(h/p)integral_a^b P_R,p^physical ds
          +integral_a^b B_tr,p ds
          -(h/p)[H_p(b)-H_p(a)]
          -(h delta/p)integral_a^b O_tr,p ds
          +(h/p)[integral_a^b C_A,p ds+C_0,p].           (ZTD8)

This is precisely the original physical discounted power balance.
The positive whole receiving source retains its favorable sign after
rearrangement. Paying the small non-A and A collision budgets does
not change the coefficient ONE of the spacetime power on the other
side of the attempted absorption.

## ZTD4. The logarithmic version has the same critical coefficient

Use raw logarithmic entropy
H_log(s)=integral n_s log r_s. Let N(s)=mass(n_s),
L_in(s)=mass(S_in)=mass(S_tr), and put

    B_in,log=integral S_in log r_s,
    B_tr,log=integral S_tr log r_s,
    O_in,log=integral S_old,in r_s,
    O_tr,log=integral S_all r_s.

The diagonal terminal derivative is

    partial_t E_log|diag
       =-[H_log+N]/h+[L_in+B_in,log]/h-O_in,log.         (ZTD9)

The A source cross term is
`(B_tr,log-B_in,log)/h-(O_tr,log-O_in,log)`; its recent unit terms
cancel because incoming and receiving source masses agree. Therefore
the same subtraction gives

    integral P_R^physical
       =H_log(b)-H_log(a)
          +(1/h)integral [H_log+N-L_in-B_tr,log]
          +integral O_tr,log
          -integral C_A,log-C_0,log.                   (ZTD10)

This is the exact physical balance behind RDG12/21. In particular
the source/death unit masses are still present and cancel only in
the stated mass identity. The diagonal entropy coefficient is one.

For zero ratios, derive ZTD9--10 with the positive regularization
used in DLG/RDG and combine the incoming/receiving expressions BEFORE
removing it. No assertion that two separate negative logarithmic
source integrals are finite is required for that cancellation. Where
the unregularized terms are integrable, ZTD9--10 hold literally;
otherwise they specify the corresponding regularized balance and
the upper inequalities used by the gate.

## ZTD5. Why this is structural, and the new estimate still needed

For any differentiable convex perspective integral m Phi(n/m), the
terminal recent derivative contributes

    -(1/h)integral m r Phi'(r),

which is exactly the physical discounted death term. Its incoming
source pairs with Phi'(r); the whole incoming source pairs with
Phi(r)-r Phi'(r). Subtracting the full postweight A operator replaces
those two incoming sources by their receiving sources, with no
change to the death coefficient. Powers and logarithms are examples
of this same identity, not special failures of an entropy choice.

Thus theta=0 is allowed and removes PWH's optional future heat loss.
It does NOT by itself prove the desired diagonal bound: direct
terminal differentiation returns the full discounted entropy with
critical coefficient. The small p-1 factors in current or bridge
estimates do not automatically multiply this p/h endpoint term.

A genuine closure still needs an inequality that, after all actual
sources and endpoint terms are retained, yields a coefficient kappa<1
on the same physical discounted entropy, or yields the independent
upper current bound in RAC25/RDG24. An example of the required strict
improvement at power level would be

    (h/p) integral P_R,p^physical
       <=kappa integral H_p +C,       kappa<1,          (ZTD11)

with the remaining physical terms paid at the normalization of its
actual gate. No such strict inequality has been proved. Keeping
theta>0 instead restores the positive actual heat-observation loss
of PWH; it does not provide a free negative term. The preferred next
action is to prove or disprove a strict signed contraction using
actual evolution/source geometry, rather than to repeat the exact
zero-temperature diagonal identity as an absorption argument.
