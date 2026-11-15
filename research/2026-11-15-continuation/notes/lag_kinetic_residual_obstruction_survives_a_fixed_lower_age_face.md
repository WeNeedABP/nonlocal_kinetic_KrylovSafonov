# The kinetic residual obstruction survives any fixed lower-age payment

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **KLF**, version 1.
Status: proved extension of the pointwise obstruction in KSR; no target
counterexample and no rejection of all native signed approaches.

Exact source: KSR v1,
b3c92373f04c223ea2f61f792bde3e2ff1847871.
The full kinetic Cauchy semigroup, input-generator conventions, and
the exact slice density f(x)=g_1^1(x,0) of KSR7 are unchanged.

KSR leaves a specific loophole: replacing reference lower age tau
by a=c tau adds the favorable lower face -(c-1)P_a/a. This note
tests that actual changed formula. At sufficiently large but fixed
contrast, even an arbitrary fixed finite payment by that face cannot
repair the universal pointwise residual estimate.

## 1. The stronger estimate being tested

For d=sigma=1 and fixed A>0, suppose there were structural constants
C<infinity, kappa<infinity, and 0<=theta<1 such that

    (A L_0-L_q)K_a^A
        <=theta H_a^A+C K_a^A+kappa P_a^A/a           (KLF1)

for all a>0, every sender/receiver pair, and every increment-even
physical row between lambda and Lambda. All kernels and L_0 use
the normalization in KSR.

For the natural schedule a=c tau, the full original current is

    -H_a^A+(A L_0-L_q)K_a^A-(c-1)P_a^A/a.

Thus KLF1 with kappa=c-1 would be the proposed strict H-payment.
The calibration below allows ANY fixed finite kappa. In particular
it is not merely repeating KSR at c=1.

## 2. A second exact identity off the phase diagonal

Fix v>0 and consider sender (0,v), receiver (delta,v), with delta>0.
Define

    p_b(delta)=P_b^A((0,v),(delta,v))
       =A^(-2)b^(-3)f((delta-b v)/(A b^2)),
    K_a(delta)=int_a^infinity p_b(delta)db/b,
    H_a(delta)=int_a^infinity p_b(delta)db/b^2.

The derivative partial_delta below always holds the reference
floor a fixed. Scaling and the input transport action give

    partial_b p_b
       =-3p_b/b-(2delta/b)partial_delta p_b
                                      -T_input P_b^A.

Combine this with the backward semigroup equation
partial_b P_b^A=T_input P_b^A+A L_0^input P_b^A and integrate in b.
Exactly as in KSR13, the full receiving generator gives

    A L_0 K_a(delta)
       =5H_a(delta)-2p_a(delta)/a
                                  +2delta partial_delta H_a(delta).
                                                            (KLF2)

All upper boundaries vanish. Positive-floor derivative and even-row
integrability are those already established in KSR. There is no
differentiation of the physical coefficient and no removal of a
receiving mark.

## 3. Full-tail ballistic-peak asymptotics

KSR7--8, including differentiation of its bounded rational integral,
give

    |f(y)|+|y f'(y)|<=C(1+|y|)^(-4),
    int_R f(y)dy=1/pi.                                (KLF3)

The last identity is the Cauchy velocity marginal at zero: integrating
the joint density over its spatial coordinate leaves p_1(0)=1/pi.
In particular it includes the entire spatial tail.

Put

    b_0=delta/v,         epsilon=A delta/v^2,
    J_n(epsilon)=int_0^infinity
       s^(-n-1)f((1-s)/(epsilon s^2))ds.

At zero lower floor, the finite kernels in this off-diagonal
geometry are

    K_0(delta)=A^(-2)b_0^(-3)J_3(epsilon),
    H_0(delta)=A^(-2)b_0^(-4)J_4(epsilon).             (KLF4)

We claim

    J_3(epsilon)/epsilon ->1/pi,
    J_4(epsilon)/epsilon ->1/pi,
    J_4'(epsilon) ->1/pi,                 epsilon->0+. (KLF5)

Here is a direct domination proof. On 1/2<=s<=2, set
y=(s-1)/epsilon. The argument of f becomes
-y/(1+epsilon y)^2. Its magnitude is comparable to |y|,
uniformly on that s interval; the extra powers of s are bounded.
After division by epsilon, (KLF3) gives an integrable
C(1+|y|)^(-4) majorant. The limit of J_n/epsilon on that interval
is int f=1/pi.

Differentiating J_4 under the integral gives

    epsilon J_4'(epsilon)
      =int_0^infinity s^(-5)[-z f'(z)]ds,
         z=(1-s)/(epsilon s^2).

The same substitution and domination apply. The limit after
division by epsilon is

    int_R [-y f'(y)]dy=int_R f(y)dy=1/pi,

because y f(y) vanishes at both infinities.

The omitted s ranges are genuinely negligible, rather than cut off.
For s<=1/2, |z|>=c/(epsilon s^2), so the J_n integrand is bounded
by C epsilon^4 s^(7-n), which integrates to O(epsilon^4).
For 2<=s<=1/epsilon, |z| is comparable to 1/(epsilon s), giving
C epsilon^4 s^(3-n). This integrates to O(epsilon^3) for n=3
and O(epsilon^4 log(1/epsilon)) for n=4. For s>=1/epsilon,
boundedness of f gives O(epsilon^n). The same estimates hold
with -z f'(z) in place of f. These estimates prove KLF5 and
the differentiation assertion on the full half-line.

Consequently, as delta tends to zero with A,v fixed,

    K_0(delta) ~v/(pi A delta^2),
    H_0(delta) ~v^2/(pi A delta^3),
    delta partial_delta H_0(delta)/H_0(delta) ->-3.  (KLF6)

For the derivative, use the exact formula KLF4:
delta partial_delta log H_0=-4+epsilon J_4'/J_4.
Thus the derivative asymptotic is proved and is not inferred
from an undifferentiated equivalence alone.

## 4. A strictly positive floor with an asymptotically absent lower face

Choose a=delta^2, restricting delta small enough that a<b_0/2.
For 0<b<=a, delta-bv>=delta/2. The same rational tail estimates
give uniformly

    p_b(delta)<=C_(A,v) b^5/delta^4,
    |partial_delta p_b(delta)|
                               <=C_(A,v)b^5/delta^5.

Hence

    H_0-H_a=O_(A,v)(a^4/delta^4),
    |partial_delta H_0-partial_delta H_a|
                                  =O_(A,v)(a^4/delta^5),
    p_a/a=O_(A,v)(a^4/delta^4).

Together with KLF6 and a=delta^2, this proves

    K_a/H_a ->0,
    p_a/(a H_a) ->0,
    delta partial_delta H_a/H_a ->-3.               (KLF7)

The derivative in KLF7 is still taken at fixed a and then
evaluated at a=delta^2. It is not the total derivative of the
moving-floor function H_(delta^2)(delta).

Finally KLF2 gives the second residual ratio

    A L_0 K_(delta^2)^A((0,v),(delta,v))
                  /H_(delta^2)^A((0,v),(delta,v))
                                     -> -1.         (KLF8)

The favorable lower-age face is negligible in this limit,
irrespective of its fixed finite multiplier kappa.

## 5. Incompatibility with the existing positive ratio

KSR14 supplies a different family, at sender=receiver (0,v_1),
v_1!=0, where

    A L_0 K_a/H_a ->5,
    K_a/H_a ->0,
    P_a/(aH_a) ->0,                         a->0.

Applying KLF1 to that family with the constant physical row
q=lambda gives

    5(1-lambda/A)<=theta.                            (KLF9)

Apply KLF1 to the forward ballistic family KLF7--8 with
q=Lambda. It forces

    Lambda/A-1<=theta.                               (KLF10)

Both lower-face and C K payments disappear in both tests.
The necessary parameter interval is therefore

    Lambda/(1+theta) <=A<=5lambda/(5-theta).          (KLF11)

For every 0<=theta<1 this is impossible whenever

    Lambda/lambda >=5/2.                             (KLF12)

If desired, use v_1=1 for the first family and v=2 for the
second, and put the two scalar row values into one measurable
increment-even q(v,w) that is constant in w at those senders.
Thus the two tests are compatible with one admissible physical
coefficient. This is a failure at one fixed contrast, not a
sequence sending ellipticity constants to infinity.

## 6. Exact scope and the next useful change

KLF disproves the proposed universal pointwise kernel estimate
even after any fixed lower-age acceleration has supplied its
real extra face. It does not prove that an actual native signed
integral violates its desired estimate, and it does not construct
a target-admissible irregular PDE solution.

Both positive and negative ratios were obtained with the full
kinetic semigroup, its true input flight, and all Cauchy tails.
A successful use of the semigroup extension must exploit
something outside KLF1: an actual posterior/native cancellation,
a genuinely different reference kernel or source representation,
or another favorable current whose mathematical provenance is
explicit. Increasing the reference diffusion or merely adding
a fixed lower face cannot prove KLF1 in the full target class.

