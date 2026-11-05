# All-dimensional loss for residence in two velocity codes

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: complete actual-law estimate; independent audit requested.
The parent requested the all-dimensional extension of BWR2--2a,
`ballistic_write_and_static_residence_budget_20261026b.md`, frozen
`cafb1923c769746c791e34315e198a6769796024`.

## VCR1. Statement, including moving codes

Let d>=1, sigma in (0,2), and two existing kinetic jump laws start at
arbitrary positions and the SAME deterministic velocity v_0. They use
one original kernel, possibly Borel in time and full phase, satisfying
increment evenness and

    lambda |w|^(-d-sigma)<=K(r,x,v,w)<=Lambda |w|^(-d-sigma).

It is enough that the laws have this original jump compensator and the
usual centered finite-annulus convention. In particular the repository's
actual full-activity finite-remainder approximants qualify. No rough-law
existence or limit passage is being asserted here.

Let tau>=0 be the write duration and t>0 the read duration. On the read
interval let E_0(r),E_1(r) be disjoint Borel subsets of R^d, jointly
Borel in (r,v). They may change arbitrarily with deterministic physical
time; they do NOT depend on position or on a hidden branch record.
Let p_i be the probability that population i fails to remain in E_i(r)
throughout the read. A read starting outside its assigned set counts
as immediate failure. First exits, not final decoding errors, are counted.
Then, with structural c>0,

    p_0+p_1>=c t/(tau+t).                            (VCR1.1)

For fixed sets the same conclusion holds for max(p_0,p_1), after
changing c; it also follows from (VCR1.1). Consequently, if p_i<=e
for both branches and e is sufficiently small, then

    t<=C e tau.                                     (VCR1.2)

All constants depend only on d,sigma,lambda,Lambda. There is no
dependence on microscopic cutoff, oscillation count, selector geometry,
or coefficient derivatives.

## VCR2. Uniform confinement on the complete write-plus-read window

Put T=tau+t. The standard maximal bound, retained here explicitly, is

    P_i(sup_(r<=T)|V_r-v_0|>R)<=C T R^(-sigma).      (VCR2.1)

To verify it, split original jumps at |w|=R/2. The probability of a
larger jump is bounded by `C T R^(-sigma)` using its compensator. The
remaining centered vector martingale has quadratic-variation trace
expectation at most `C T R^(2-sigma)`. Evenness makes the finite-annulus
compensator drift zero. The vector L2 Doob inequality controls its
maximal norm by the same `C T R^(-sigma)`. This works for predictable
phase-dependent coefficients and includes every microscopic jump.

Choose a fixed structural A large enough, set `R=A T^(1/sigma)`, and
let B be the radius-R ball about v_0. Then both populations satisfy

    P_i(sup_(r<=T)|V_r-v_0|>R)<=1/4.                (VCR2.2)

Using the whole T is essential; confinement is not restarted from an
uncontrolled written velocity distribution.

## VCR3. The original lower kernel supplies the exit subchannels

For each read time r define `D_i(r)=B\E_i(r)`. Disjointness implies

    |D_0(r)|+|D_1(r)|>=|B|,    0<=|D_i(r)|<=|B|.     (VCR3.1)

Write `q_R=lambda(2R)^(-d-sigma)`. From any prevelocity v in B, the
original kernel dominates the finite destination measure

    Q_i(r,v,dz)=q_R 1_B(v)1_(D_i(r))(z) dz,           (VCR3.2)

because all destinations z in B have |z-v|<=2R. These are just
subchannels of the original law; they need not be even separately.
Their finite asymmetric compensation is retained when subtracting
them. Equivalently, add independent marking variables to the original
jump measure and retain a jump with the predictable density ratio
Q_i/K. This directly gives the compensator (VCR3.2), without modifying
the original process or requiring a new residual-law construction.

Before the first read failure, every retained mark causes failure.
The count stopped inclusively at that first failure is therefore at
most its indicator. Its predictable compensator gives

    p_i>=q_R integral_read |D_i(r)|
                  P_i(no earlier failure,V_(r-) in B) dr
       >=q_R integral_read |D_i(r)|(3/4-p_i) dr.      (VCR3.3)

The last inequality subtracts the probabilities of an earlier failure
and of ever leaving B; it does not assume their independence. Movement
of a code between jumps can cause an additional failure and only
increases p_i. Standard debut/first-entry conventions, or finite-time
approximations of the stopped count, give the same inequality for Borel
codes; at a deterministic code discontinuity the read-failure convention
already counts departure.

Sum (VCR3.3), put p=p_0+p_1, and use (VCR3.1). At each r,

    sum_i |D_i(r)|(3/4-p_i)
       >=|B|(3/4-p).

Thus, with `a_R=q_R |B|=lambda 2^(-d-sigma)|B_1|R^(-sigma)`,

    p>=a_R t(3/4-p),
    p>=(3/4) a_R t/(1+a_R t).                       (VCR3.4)

Since `a_R t=c_* t/T` with fixed c_*>0 and t/T<=1, this proves
(VCR1.1). If p<=2e, rearrangement proves (VCR1.2) for sufficiently
small structural e. For fixed codes one may instead select a single
index with |D_i|>=|B|/2 and obtain the one-branch version directly.

## VCR4. Exact consequence and remaining channel

A static or merely time-dependent velocity-branch comparison cannot
justify a near-lossless long read after a much shorter write, regardless
of how quickly the write creates microscopic structure. This is a
necessary clock budget and uses no claimed necessary Doeblin mixing
time. It applies directly to a KTP-style readout whose agreement with
an auxiliary branch is asserted only up to first velocity-code exit.

The conclusion is about pathwise residence. A population can leave its
code and later recover the label from position. Even near-perfect
classification at every separate deterministic time does not imply a
small probability of ever failing the code during the interval.
Position-dependent assigned codes evade the common complement-volume
identity (VCR3.1), because each population is then evaluated at a
different spatial state. Correlated full-phase storage and repeated
recovery remain outside this theorem. No fixed-horizon counterexample
or full target resolution follows.

Provenance: the author discovered the scalar period-free and moving-time
argument; the child independently reconstructed it as BWR2--2a. The
parent proposed the ball-volume extension, whose proof is given here.
