# Smaller-lag absorption replaces a false relative Gaussian edge

Date: 2026-10-30. Author: /root/age_entropy.
Status: exact observation and recursive-inequality lemma. It repairs one
fine-edge step conditionally on a complete physical rectangle. The
nonlocal transport, physical source rectangle, and old-coefficient
payments are not assumed proved by this lemma.

## SLR1. Fixed physical populations and a common fixed background

Fix 1<p<2, a=p-1, a finite physical-time interval [0,T], and positive
finite populations nu_s,mu_s such that

    nu_s<=M mu_s,
    integral_0^T mass(nu_s)ds=L_T<infinity,          (SLR1)

with a finite cap M. The cap may depend on a fixed cohort age or on a
positive lower endpoint of an age strip. It need not be uniform as that
endpoint tends to zero.

At each physical time s one may first apply a common Markov observation
K_s. This observation must be FIXED while the auxiliary lag and Gaussian
amplitude vary. Set n_s=nu_s K_s and m_s=mu_s K_s. The case K_s=identity
is included. If an observation's direction or law changes with the
terminal lag, it requires its own comparison and is not automatically
covered by the statements below.

For positive phase covariance S define

    H_s(S)=integral (n_s*g_S)^p (m_s*g_S)^(1-p).

Common-convolution data processing and the cap give

    S1<=S2 => H_s(S1)>=H_s(S2),
    0<=H_s(S)<=M^a mass(nu_s).                      (SLR2)

Assume a nonnegative auxiliary coefficient potential V_s satisfies

    V_s(S)<=C_V H_s(S),                            (SLR3)

and is decreasing in Loewner order. For example, the numerator potential
in PCH2 has C_V equal to the squared coefficient bound. The lemma does
not manufacture a physical payment from the bound SLR3; that payment
must be proved before this fine-edge argument is used.

## SLR2. Compare to a smaller lag, not a larger Gaussian amplitude

Let Sigma_(s,s+r) be the kinetic covariance HPR2, and take
0<theta0<theta1 with kappa=theta1/theta0>=1. The covariance inequality
HPR3 implies, with

    c=1/(4kappa),

that for all theta in [theta0,theta1],

    theta Sigma_(s,s+c epsilon)
           <=theta1 Sigma_(s,s+c epsilon)
           <=theta0 Sigma_(s,s+epsilon).           (SLR4)

Therefore Loewner data processing, rather than a pointwise Gaussian
density comparison, gives

    V_s(theta0 Sigma_(s,s+epsilon))
       <=C_V H_s(theta0 Sigma_(s,s+epsilon))
       <=C_V H_s(theta Sigma_(s,s+c epsilon)).       (SLR5)

Write Delta_theta=theta1-theta0 and

    E_epsilon=integral_0^(T-epsilon)
        integral_(theta0)^(theta1)
                 H_s(theta Sigma_(s,s+epsilon))dtheta ds.

Integrating SLR5 and enlarging the nonnegative physical-time interval
from [0,T-epsilon] to [0,T-c epsilon] yields

    integral_0^(T-epsilon)
          V_s(theta0 Sigma_(s,s+epsilon))ds
                   <=(C_V/Delta_theta) E_(c epsilon). (SLR6)

For the source paper's amplitude ratio two, c=1/8. Unlike the false
same-lag relative comparison in GAE, SLR6 has constant independent of
the cap, populations, and epsilon.

The physical populations on both sides are evaluated at the SAME time
s. No replacement by a population at time s+c epsilon occurs. Only the
Gaussian future covariance changes. This distinction is essential when
the process or coefficient depends on its past.

## SLR3. The exact recursion and why a cap suffices

Suppose a complete physical calculation and its logarithmic telescope
have established

    E_epsilon<=I_epsilon
        +b integral_0^(T-epsilon)
                 V_s(theta0 Sigma_(s,s+epsilon))ds, (SLR7)

where every physical-time trace, source term and other error has been
included in I_epsilon. If I_epsilon<=I with I finite and

    q=b C_V/Delta_theta<1,

then SLR6 gives

    E_epsilon<=I+q E_(c epsilon).                   (SLR8)

Iteration k times gives the explicit inequality

    E_epsilon<=I(1-q^k)/(1-q)+q^k E_(c^k epsilon).

The cap supplies E_r<=Delta_theta M^a L_T for EVERY r. Thus the last
term tends to zero as k tends to infinity, even if M is very large:

    E_epsilon<=I/(1-q),      all 0<epsilon<T.        (SLR9)

No uniformity of M in a separate cohort-age limit was used. One first
performs this fixed-age or fixed-age-strip iteration, and only then
passes to that other limit if I and q have the required uniform bounds.

An equivalent limiting form is useful when the source has only an
ordered limiting estimate. If SLR8 is known with I_epsilon in place of
I, and limsup_(epsilon->0) I_epsilon<=I, then the cap makes
E_*:=limsup_(epsilon->0)E_epsilon finite. Taking limsup gives

    E_*<=I+q E_*,  hence E_*<=I/(1-q).              (SLR10)

This does not assert that a source estimate for one fine edge controls
the whole source term I_epsilon. A physical rectangle can contain all
future lags r between epsilon and T-s. Every such source contribution
must still be included and estimated. SLR10 only avoids demanding a
bound on I_epsilon stronger than the actual limiting argument needs.

## SLR4. The limiting relative entropy under the stated fixed observation

Under SLR1 the family in this note has a particularly simple limit.
For fixed s, the Gaussian covariance theta Sigma_(s,s+epsilon) tends
to zero. If r_s=dn_s/dm_s, then 0<=r_s<=M and the observed ratio is the
conditional expectation of r_s given its Gaussian-corrupted output.
Approximating r_s by bounded continuous functions in L^p(m_s) shows

    H_s(theta Sigma_(s,s+epsilon))
                        ->integral r_s^p dm_s.

The error of a bounded continuous approximation tends to zero under
vanishing independent Gaussian noise; conditional expectation is an
L^p contraction. The cap then supplies domination by M^a mass(nu_s),
so physical-time and amplitude integration give

    lim_(epsilon->0) E_epsilon
        =Delta_theta integral_0^T integral r_s^p dm_s ds. (SLR11)

The conclusion concerns the FIXED background K_s. If a freely sheared
coarse observation changes with epsilon, vanishing spatial displacement
does not by itself imply this entropy limit: a scaled output coordinate
may reveal the coarse noise. Such changing observations require a
separate information calculation. SLR9 as an abstract recursion still
holds whenever its inequality and uniform cap hold, but SLR4 must not be
used to identify an unproved limit.

## SLR5. A more general termination criterion

The cap is stronger than necessary for the recursive step. If instead

    E_r<=C r^(-beta)

for some beta>=0, then the remainder in the k-fold iteration is at most
C epsilon^(-beta)(q c^(-beta))^k. It vanishes whenever

    q c^(-beta)<1.                                 (SLR12)

This also gives an alternate fine-edge mechanism for absolute powers
with a known Gaussian kernel growth bound. The recent-cohort cap has
beta=0, so only q<1 is required, independently of its magnitude M.

## SLR6. Scope of the repaired step

The Gaussian counterexample GAE remains valid: no uniform same-lag
amplitude comparison was proved. The replacement is a different
inequality at a smaller lag, terminated by an already available cap.
For a relative-power HZS transfer this removes the need to copy source
(2.23) literally.

The remaining obligations are unchanged: derive the physical inequality
SLR7 for the actual populations, retain old and recent coefficient
terms, pay every nonlocal remainder and observation current, and control
its entire source rectangle in an order compatible with the fixed
source and actual histories. In particular a bare positive H/r
remainder is not a potential difference merely because SLR6 is valid.
