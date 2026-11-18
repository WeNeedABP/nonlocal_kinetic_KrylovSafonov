# Signed zero-axis potentials with a controlled coarse density band

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **SCB28**, version 1.
Status: proved conditional algebraic obstruction to a LOCAL ALL-GRADIENT
auxiliary-potential ansatz. It strengthens PSO28 by replacing global
nonnegativity with a bounded negative part on one fixed coarse
log-density band. It does not rule out spatially integrated
cancellation, observation-dependent potentials, or native history.

The complete target remains open. This note is a stress test of a
proposed coefficient-current completion, not a counterexample to
kinetic Holder regularity.

## 1. Precise statement

Fix A0,A1>0 with Delta=A1-A0 nonzero and
0<=theta<min(A0,A1). Write

    P=P0+P1,    s=log P,    u=P1/P,    U=u(1-u),
    A_tilde=u A0+(1-u)A1,
    c(u)=(A_tilde-theta)/U.

Consider a candidate potential

    Q(P0,P1)=P phi(s,u)

on a strip containing [0,Z] x (0,1), Z>5. Assume phi is C2 in
the open strip, continuous to u=0,1, and

    phi(s,0)=phi(s,1)=0.                                  (SCB1)

The potential is allowed to be signed and to depend on Z.

Suppose the exact Shannon copy-minus-physical current is paid
pointwise for EVERY pair of scalar gradients g=(log P)' and v=u':

    -Delta g v-c(u)v^2
        <=(phi_s+phi_ss)g^2+2phi_su g v+phi_uu v^2.        (SCB2)

Equivalently, the symmetric matrix with entries

    a=phi_s+phi_ss,
    b=phi_uu+c(u),
    d=phi_su+Delta/2                                     (SCB3)

is positive semidefinite everywhere.

Assume only the following coarse-band lower bound, with B0>=0:

    phi(s,u)>=-B0    for 0<=s<=2, 0<=u<=1.               (SCB4)

Then there is a structural constant C, depending on A0,A1,theta
but not on Z, B0, or the candidate, such that

    Z <= C(1+B0)^2.                                     (SCB5)

Consequently, a family satisfying SCB1--2 on strips with Z tending
to infinity must have an unbounded negative part already on the
fixed band 0<=s<=2. More quantitatively, any bound B0 valid in SCB4
must satisfy B0 >= c sqrt(Z)-1 after changing structural constants.

The same conclusion holds for the exact CSP current described
in Section 4, on any family of strips with

    0<delta<=1/2,    delta Z<=M0,                        (SCB6)

where M0 is fixed and the constant in SCB5 may depend on M0.
Thus the EWR/PEA regime delta Z -> 0 is included. The conclusion
does not require replacing CSP by a formal Shannon limit.

## 2. Angular positivity gives a global upper bound

From b>=0 in SCB3,

    phi_uu >= -c(u).

Set

    F(u)=-(A1-theta)u log u
                         -(A0-theta)(1-u)log(1-u).

Then F(0)=F(1)=0 and -F''=c. Therefore phi-F is convex in u
and has zero endpoint values, so

    phi(s,u)<=F(u)<=B                                  (SCB7)

for a structural B. This uses no nonnegativity of phi.

The radial condition a>=0 says

    (exp(s) phi_s)' >=0.                               (SCB8)

For 0<=t<=1, it follows that

    phi_s(t,u)<=exp(1-t)phi_s(1,u).

After integration,

    phi(1,u)-phi(0,u)
        <=(exp(1)-1)phi_s(1,u).

Using SCB4 and SCB7 on the two endpoints gives

    phi_s(1,u)>=-(B0+B)/(exp(1)-1).                     (SCB9)

For s>=1, SCB8 now gives

    phi_s(s,u)>=exp(1-s)phi_s(1,u)
               >=-C(1+B0)exp(1-s).

Integrating once more and using phi(1,u)>=-B0 yields the
GLOBAL high-density-strip lower bound

    -C(1+B0)<=phi(s,u)<=B,   1<=s<=Z.                  (SCB10)

This is the mechanism absent from a merely signed heuristic:
a negative value cannot first become very large at high density
while the radial quadratic remains nonnegative and a preceding
fixed band stays controlled.

## 3. The rectangle contradiction and its quantitative dependence

Put I=[2,Z-1], L=Z-3 and U0=[1/4,3/4].
All bounds below are uniform in Z and in the candidate.

The radial monotonicity SCB8 and the upper and lower bounds
SCB10 give, for s in I,

    |phi_s(s,u)|<=C(1+B0).                             (SCB11)

Indeed integrate SCB8 forward and backward over one unit of s:

    phi(s+1)-phi(s)>=(1-exp(-1))phi_s(s),
    phi(s)-phi(s-1)<=(exp(1)-1)phi_s(s).

Both differences are bounded by SCB10. Consequently,

    0<=int_(I x U0) a
        =int_U0 [phi_s+phi]_(2)^(Z-1) du
        <=C(1+B0).                                    (SCB12)

On [1/8,7/8], the angular lower bound phi_uu>=-C and SCB10
bound phi_u on U0 by C(1+B0). For example, the two one-sided
Taylor inequalities over distance 1/8 give the claim. Hence

    0<=int_(I x U0) b
        =int_I [phi_u(s,3/4)-phi_u(s,1/4)
                          +int_U0 c(u)du] ds
        <=C(1+B0)L.                                   (SCB13)

The mixed derivative has an exact boundary integral:

    int_(I x U0) phi_su
        =phi(Z-1,3/4)-phi(Z-1,1/4)
          -phi(2,3/4)+phi(2,1/4).

Its absolute value is at most C(1+B0). Thus

    |int_(I x U0) d|
        >=(|Delta|/2)|U0|L-C(1+B0).                   (SCB14)

Positive semidefiniteness implies |d|<=sqrt(a b).
Cauchy--Schwarz, SCB12 and SCB13 give the upper bound

    |int_(I x U0) d|<=C(1+B0)sqrt(L).                 (SCB15)

Combining SCB14--15 and solving the quadratic inequality in
sqrt(L) proves SCB5. There is no hidden dependence on the
nominal multiplicative size of the potential: SCB7 already
controls its positive part.

The fixed coarse band may be translated to [s0,s0+2] for any
fixed finite s0. Replace s by s-s0 throughout. For Shannon the
constants are unchanged; the CSP constants below can absorb
the harmless bounded factor exp(delta s0).

## 4. Exact CSP extension for bounded delta Z

Use the exact notation of PSO28 and CSP28:

    r=1+delta,
    k_delta(u)=u^r+(1-u)^r-2^(-delta),
    A_bar=(1-u)A0+u A1.

CSP's linear monotone repair has zero Hessian. Its nonlinear
part is -P^r k_delta(u)/delta. The exact copy-minus-physical
quadratic, divided by P, is

    J_delta/P=j00 g^2+2j01 g v+j11 v^2,

where

    j00=-exp(delta s)[r k_delta(A_bar-theta)
                                  +k_delta' U Delta],

    2j01=-exp(delta s)[r k_delta Delta
                 +k_delta'(A0+A1-2theta)
                 +(k_delta''/delta)U Delta],

    j11=-exp(delta s)[k_delta' Delta
                      +(k_delta''/delta)(A_tilde-theta)].       (SCB16)

These are the exact formulas PSO10, independently reconstructed
in the PSO audit. Under SCB6 they imply on 0<=s<=Z:

    |j00|<=C_M delta,       j11>=-C_M/U.                       (SCB17)

On the fixed interior interval U0, the bracket in the middle
line of SCB16 converges uniformly to Delta as delta tends to
zero. Since exp(delta s)>=1 on this high-density strip, for
all sufficiently small structural delta,

    sign(Delta)(-j01)>=|Delta|/4
                         on [0,Z] x U0.                      (SCB18)

The smallness here concerns delta itself, not delta Z.
If delta is bounded below by this fixed threshold, SCB6 already
bounds Z structurally, so only SCB18's regime needs attention.

The required positive semidefinite matrix now has entries

    a=phi_s+phi_ss-j00,
    b=phi_uu-j11,
    d=phi_su-j01.                                             (SCB19)

The condition b>=0 and SCB17 give phi_uu>=-C_M/U. As in
Section 2, zero axis values imply

    phi<=C_M[-u log u-(1-u)log(1-u)]<=B_M.                     (SCB20)

The radial condition gives phi_s+phi_ss>=-C_M delta.
Define

    chi(s,u)=phi(s,u)+C_M delta s.

Then chi_s+chi_ss>=0. On the coarse band, chi is bounded below
by -B0 and above by B_M+2C_M delta. Repeating SCB9--10 for chi,
and then subtracting C_M delta s, yields

    -C_M(1+B0)<=phi(s,u)<=B_M,    1<=s<=Z,                    (SCB21)

because delta Z<=M0. The constant may depend on M0, but not
on Z, delta, or the candidate.

The same one-unit radial argument, now applied to chi, bounds
phi_s on I by C_M(1+B0). Therefore

    int a<=C_M(1+B0)+C_M delta L<=C_M(1+B0),
    int b<=C_M(1+B0)L.                                       (SCB22)

The mixed integral has the same boundary term as in SCB14.
Using the uniform sign SCB18,

    sign(Delta) int d
        >=(|Delta|/4)|U0|L-C_M(1+B0).                      (SCB23)

Positive semidefiniteness and Cauchy--Schwarz again yield SCB5.

This is a direct exact-CSP argument. No exchange of a small
delta limit with arbitrary gradient magnitudes is used.

## 5. Scope for the current research interface

SCB28 applies after fixing any coefficient labels in a proposed
potential. A general potential of colored densities and fixed
Hilbert-valued coefficient moments restricts to the scalar fiber
Q=P phi(s,u) when those moments take constant color-conditional
values. The two latent colors may occupy distinct phase slices
under one common row; constant conditional labels do not require
two different phase laws. A shared-original-bit conditional
product leaves this scalar one-block test available.

The result also applies to an all-pairs pointwise finite-jump
inequality whose small-pair expansion is SCB2 or SCB19. It does
not prove that a full stable SPATIALLY INTEGRATED identity has
this pointwise structure.

In particular none of the following is excluded:

- a signed potential controlled only after integration against
  the actual coarse population, rather than uniformly on every
  posterior u in a density band;
- a nonzero pure-axis baseline with its COMPLETE fine-face
  cancellation or other payment;
- explicit output, covariance, time, or active-mask dependence,
  including every resulting derivative;
- Gaussian restrictions on realizable simultaneous jets, full
  receiving-tail compensation, or native history;
- a signed spatially integrated identity using several currents.

The distinction between a fixed coefficient dictionary b and
h-dependent active masks c_h remains as in EWR28. If a potential
depends on a masked conditional coefficient itself, its mask
derivative must be retained. SCB28 does not remove that term.

A spatially integrated coarse bound cannot silently be promoted
to SCB4. Conversely, merely allowing phi to be negative does not
repair the particular all-gradient ansatz if one also demands a
uniformly bounded negative part on a fixed preceding density band.

## 6. Dependencies and next action

- PSO28 v1:
  product_positive_scalar_potential_log_density_strip_obstruction.md,
  blob 0adc1c3371edbed97c45bb8f7a1e1aeb380d6795.
- Independent PSO audit:
  ../audits/receiving_audit_positive_scalar_log_strip_obstruction.md,
  blob 4aa6f1793bd48ce56fb61f37138cd6c944fa239c.
- CSP28 v2:
  product_concave_signed_binary_power_and_small_density_correction.md,
  blob 63c7990674ab58bf8a66cecf64aeb09c3c618a56.
- CSE28 v1:
  receiving_concave_binary_finite_edge_density_score_test.md,
  blob 12465788fe017c9f54ec3f781d947f972dedf161.

Next executable action: test an actually spatially integrated
signed coefficient current, retaining its axis baseline and
coarse integral. SCB28 identifies a precise local shortcut that
does not supply that theorem.
