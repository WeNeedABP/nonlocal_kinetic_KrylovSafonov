# Uniform integrability after forgetting the Galilean record clock

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary consequence of GPR/GJB and FGR, author checked;
independent review requested.

This proves actual GALILEAN PHASE uniform integrability, in two variables
(y,u). It does not prove uniform integrability in (physical clock,y,u),
and it is not a density estimate for the actual process at a deterministic
future time.

## GUI1. Pressure records have an L2 density

Use the bounded one-dimensional source geometry, a smooth receiving
probability density H of compact support, and a BV time gate a. Choose
p=2 using audited GPR/GJB, or p=1+beta<2 in audited FGR's admissible range.
The p-pressure first-reset law has Galilean record density zeta_p(y,u)
in BV(R^2), with uniformly bounded BV norm and fixed compact support.
The two-dimensional BV Sobolev inequality therefore gives

    ||zeta_p||_L2 <= C.                             (GUI1.1)

One elementary proof in the present compact-support setting is to bound a
smooth density pointwise both by its full y-variation on the horizontal
line and by its full u-variation on the vertical line. The product of
these two bounds dominates its square. Integrating gives
||zeta_p||_2^2<=||partial_y zeta_p||_1||partial_u zeta_p||_1;
mollification and Fatou give the BV version. No additional density theorem
is being invoked for the original law.

The ordinary first-reset law has rate q a, receiving mark H, and record
(Y,U)=(X_S-U S,U). Both the ordinary and p-pressure clocks are constructed
on the SAME original pre-reset path and use the same allowed pre-reset
domain stop. Their survival factors xi_0,xi_p obey

    exp(-qT)<=xi_0,xi_p<=1,
    xi_0<=exp(qT)xi_p.                              (GUI1.2)

In a backward application S is the absolute physical clock, exactly as in
revised GPR; no identification of separate elapsed clocks is made.

## GUI2. The ordinary record has a uniform weak-Lr density

Let P be the ordinary successful Galilean phase record measure. For any
Borel E subset R^2 and 0<delta<=1, split its source integral according to
|V-U|<delta and its complement. The near-diagonal mass is at most

    2 q ||H||_infinity T delta,

because u is integrated against a bounded density BEFORE the expectation;
no conditional velocity density of the original process is used. On the
complement, the exact Cox formulas and GUI1.2 give domination by
D^p exp(qT)delta^(-p) times the p-pressure phase record. Thus

    P(E)<=C[delta+delta^(-p)|E|^(1/2)].              (GUI2.1)

Optimizing delta, and using total mass for large sets, yields

    P(E)<=C |E|^theta,     theta=1/[2(p+1)],         (GUI2.2)

on sets of area at most one. In particular P is absolutely continuous and
its density belongs uniformly to weak L^r, with

    r=1/(1-theta)=2(p+1)/(2p+1)>1.                  (GUI2.3)

For example p=2 gives weak L^(6/5). The fractional p<2 improves this
exponent. On the fixed bounded phase support, every strong L^r' norm with
1<=r'<r is also uniformly bounded. These conclusions concern every
admissible original coefficient in the stated actual-process interface.

An ordinary first-reset likelihood cap removes a submeasure of P, provided
its triggering reset is retained and its stopping rule admits all H marks.
Its phase density therefore inherits the same uniform-integrability bound.
No comparison between DIFFERENT cap stopping rules is used in GUI2.1.

## GUI3. The signed endpoint current also has phase UI

Consider the SGC joint phase measures after forgetting physical clock,
with any one survival factor bounded between exp(-qT) and one and a fixed
bounded nonnegative gate. Its ordinary component has weight H(u), its
pressure component M has weight H(u)|V-u|, and its flux Q has weight
H(u)B_V(u-V).

The same comparison with an admissible p-pressure record applies. For M,
the near-diagonal mass is O(delta^2), and the off-diagonal factor is
delta^(-(p-1)). Consequently

    M(E)<=C |E|^(1/(p+1)).                          (GUI3.1)

For Q, choose any

    max(0,sigma-1)<gamma<1.

The exact SGC kernel obeys B_v(z)<=C_gamma |z|^(-gamma) on 0<|z|<=D,
with the constant allowed to depend on the fixed jump cutoff L and source
geometry. This follows directly from its defining stable integral; the
strict inequality also handles the logarithm at sigma=1. Thus the near-
diagonal receiving-u mass is O(delta^(1-gamma)), while off the diagonal
Q is dominated by C delta^(-(p+gamma)) times the p-pressure record.
Optimizing gives

    Q(E)<=C |E|^[(1-gamma)/(2(p+1))].                (GUI3.2)

For example gamma=sigma/2 is admissible for every 0<sigma<2. The positive
compensated phase current N=M+Q_S inherits the weaker of these positive
exponents because the physical clock is bounded. Its signed clock component
C is dominated by the ordinary record estimate. Hence all components of
SGC's PHASE current are uniformly integrable and bounded in some weak Lr
with r>1. Bounded incoming solution labels preserve these bounds.

For this comparison, take a=1 or a BV gate bounded below on the common
observation window. If a current carries an arbitrary fixed bounded BV
gate, use the p-pressure construction with that same gate, so its positive
source factor cancels in the off-diagonal comparison. The survival-factor
comparison remains GUI1.2. Different receiving weights can instead be
dominated by a smooth positive reference receiving density on their fixed
compact supports.

## GUI4. Exact limitation

The physical clock has been integrated out in every Lr estimate above.
Conditional clocks can still be singular on a common positive phase
measure: the straight-graph examples in GJB already have integrable phase
densities and distinct deterministic conditional clocks. Thus GUI does
not supply the RCE conditional-clock affinity premise.

These bounds do provide a legitimate weak-L1 compactness interface for
the derived phase records and SGC currents, without assuming any uniform
forward phase density of the original process. Passing a solution-weighted
identity to a limit still requires retaining the joint clock correlation;
phase uniform integrability alone does not justify multiplying unrelated
weak limits or deleting that correlation.
