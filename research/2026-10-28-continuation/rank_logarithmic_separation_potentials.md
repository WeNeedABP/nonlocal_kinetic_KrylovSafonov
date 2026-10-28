# Explicit integrable potentials for logarithmic label separation

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: proved auxiliary consequence of LDB; audit requested.
No CDF-rank trace or unrestricted Holder theorem is claimed.

## LSPT1. A deterministic dual representation without transport duality

Let nu_i(dt,dx)=dt mu_i(t,dx), i=0,1, be the finite tagged measures in
LDB1, with total mass M and all-same-time-subcouplings logarithmic budget
C_L. There exist nonnegative extended Borel functions Phi_i(t,x) such
that, for every t at which the kernels have been defined and all x,y,

    log_+(1/|x-y|) <= Phi_0(t,x)+Phi_1(t,y),                 (LSPT1.1)

and

    int Phi_0 dnu_0 + int Phi_1 dnu_1 <= C_d(C_L+M).        (LSPT1.2)

In particular Phi_i is finite nu_i-almost everywhere. No ordinary
density of either spatial measure is assumed, and physical time is not
perturbed. The values at null times may be defined arbitrarily; setting
both potentials to infinity there retains (LSPT1.1).

## LSPT2. Construction from the minority charge at every dyadic scale

Use LDB2's fixed-translate dyadic grids, but only for the finite set

    Theta = {0,1/3,2/3}^d.

For each theta,n,t and cube Q in that grid, designate tag zero as the
minority when mu_0(t,Q)<=mu_1(t,Q), and designate tag one otherwise.
Thus exactly one tag is designated even in a tie. Define

    c_(i,theta,n)(t,x)
       =1 if tag i is designated in the level-n cube containing x,
        0 otherwise,
    P_i(t,x)=sum_(theta in Theta) sum_(n>=0)c_(i,theta,n)(t,x).

These are nonnegative extended Borel functions. Indeed each level is a
countable sum of products of a measurable cell-mass comparison with a
fixed cell indicator. Moreover

    sum_(i=0)^1 int c_(i,theta,n) dnu_i = E_n(theta).

LDB2.4, summed over theta, therefore gives

    sum_i int P_i dnu_i
       <= 3^d [C_L/log(2)+(1+log_2(sqrt(d)))M].             (LSPT2.1)

If x and y are in one common cell at a given grid level, then
c_(0,theta,n)(t,x)+c_(1,theta,n)(t,y)=1, independently of their masses.
If they share a level-n cell, nesting shows

    P_0(t,x)+P_1(t,y) >= n+1.                             (LSPT2.2)

Here is the needed adjacent-grid fact, including its compatibility
across levels. Put delta=|x-y|_infinity. If 0<delta<1/12, choose n>=0
such that r=2^(-n) satisfies 6delta<=r<12delta. The residues modulo r of
0,1/3,2/3 are a permutation of 0,r/3,2r/3, because r is dyadic. In each
coordinate the closed interval between x_j and y_j has length at most
delta<r/3. At most one of those three boundary families meets that
interval; choose a shift whose boundaries avoid it. The d coordinate
choices form a theta in Theta for which x,y are in one level-n cube.
All its coarser cubes are common as well, since each fixed translate
forms a nested grid. Consequently (LSPT2.2) and r<12delta imply

    log_+(1/|x-y|)
       <= log(1/delta) < n log(2)+log(12)
       <= log(2)[P_0(t,x)+P_1(t,y)]+log(12).                (LSPT2.3)

If delta>=1/12, the same last bound holds since its left side is at
most log(12). If x=y, each grid charges one of the two tags at every
level, so the right side is infinity. Thus define

    Phi_i = log(2) P_i + (1/2)log(12).

Equations (LSPT2.1)--(LSPT2.3) prove (LSPT1.1)--(LSPT1.2).

## LSPT3. Nested separated cores with an integrable discarded mass

For R>=0 define the Borel spatial sections

    G_i(t,R)={x: Phi_i(t,x)<=R}.

Every point of G_0(t,R) is separated from every point of G_1(t,R) by at
least exp(-2R). More generally, the two levels R_0,R_1 are separated
by exp(-(R_0+R_1)). Their closures obey the same distance bound whenever
both sets are nonempty.

The cores increase with R and exhaust each tagged occupation up to a
null set. If

    B(R)=sum_i nu_i({(t,x):Phi_i(t,x)>R}),

then layer cake gives

    int_0^infinity B(R)dR
       =sum_i int Phi_i dnu_i <= C_d(C_L+M).                (LSPT3.1)

In particular R B(R)->0 as R tends to infinity, because B is decreasing
and integrable. This is a full-limit improvement over the uniform
Markov bound B(R)<=C/R for one fixed law. No uniform rate of the
little-o statement across arbitrary failure laws is asserted.

For the actual failure law the measures here retain SCL's positive
velocity weight W(V). Fixed bounded-velocity alive or whole-path
restrictions inherit the statement by exactly the domination argument
in LDB4. No unweighted full-velocity conclusion is inferred.

The potentials have no established temporal regularity, no semimartingale
property along actual paths, and no paid trace on pair-crossing times.
The free Cantor diagnostic DLT shows that even a finite logarithmic
coupling budget can coexist with singular rank variation. Therefore
(LSPT1.1) is an integrable spatial separation representation, not a
substitute for the missing stable-law trace or source estimate.
