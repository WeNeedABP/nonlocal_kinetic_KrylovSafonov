# A source entrance atom is paid by simultaneous jumps of the projected clock

Date: 2026-11-02. Author: /root/direct_contact.
Status: auxiliary consequence of PCA, EAM, RCT and actual source thinning;
independent audit requested. The bound permits the annular scalar optimizer
and does not close the entropy estimate.

## EJC1. Fixed actual source and a projected clock limit

Use PCA's selected law and source interval I. The source is an actual
independently thinned category of all phase jumps in a fixed finite annulus.
Write k(t,x,v,w)nu(dw)dt for the true annular jump intensity and j(w)nu(dw)dt
for the retained constant-in-state source subrow. Its rate is lambda.
The true acceptance probability is p=j/k, with 0<p<=1.

PCA constructs continuous intrinsic clocks C_ell and history clocks D_ell,
with equal characteristic measures, uniformly bounded second moments,
and a possibly discontinuous intrinsic limit C satisfying

                nu_C=beta_src^I.                              (EJC1)

All these objects refer to the same source category and the same EOS law.
C is measurable with respect to the FULL phase path; it does not read the
independent category coins. Its limiting construction does not change
this measurability.

Let T_h(t)=h^(-1) integral_(0,t] exp[-(t-s)/h]dN_s be the actual unit
exponential-age tag for this category. EAM supplies the coherent source
entrance measure and its zero-age atom m_0, with

                  h g_h^src -> m_0 in L1(beta_src^I).           (EJC2)

## EJC2. A fixed-h identity before any limiting clock passage

For every nonnegative bounded continuous phase-time test phi,

 lim_(ell->0) E integral h T_h(t)phi(t,Z_t)dC_ell(t)
                  =integral h g_h^src(t,z)phi(t,z)d beta_src^I. (EJC3)

Here h is FIXED throughout the ell limit. To check the identity, RCT
first replaces T_h under the continuous intrinsic clock C_ell by its
canonical temporal posterior trace. That trace has the universal future
functional version

 F_h(t,omega)=lim_(delta down to0)
           delta^(-1) integral_t^(t+delta) a_h(s,Z_s(omega))ds.

On the actual paths this is the regulated physical right trace. It is a
Borel function of the future phase segment, not an arbitrarily assigned
off-graph state value. SCF3 and PCA's projection replace integration
against dC_ell by integration against dD_ell for F_h phi. Truncate first;
fixed-h supremum moments and PCA's L2 bounds remove the truncation.
PCA's actual post-source layers then give

 E integral h F_h(t)phi(t,Z_t)dD_ell(t)
                -> E sum_(tau in I) h g_h^src(tau,Z_tau)phi(tau,Z_tau).

Right continuity of Z and the right limit of the regulated posterior pay
the pathwise passage. Its integrable bound is a fixed-h posterior supremum
times N_I. This proves EJC3 without comparing two different h limits.

## EJC3. Convex combinations and the correct upper-semicontinuous envelope

Use the weak subsequence in PCA4. In the Hilbert space consisting of L2
in time and the weighted countable L2 coordinates at rational times and
T, Mazur's lemma gives finite convex combinations of tails, denoted
Chat_n, converging strongly to C in those coordinates. Choose a further
subsequence with simultaneous almost sure convergence at every rational
time and T. Every Chat_n is still a continuous intrinsic increasing clock,
with the same uniform L2 terminal bound. Its associated convex combination
of the D_ell clocks still converges to the true source count.

Monotonicity gives pathwise weak Stieltjes convergence dChat_n to dC.
The rational times are continuity points of C almost surely, since PCA
proved that C has no deterministic-time atoms. Terminal convergence fixes
the total mass.

For fixed h and phi, put

                    f_h(t)=h T_h(t)phi(t,Z_t).

This is a nonnegative regulated cadlag function. Its upper-semicontinuous
envelope on the time interval is

                 f_h^*(t)=max{f_h(t-),f_h(t)},                 (EJC4)

with the natural one-sided endpoint conventions. A cadlag function has
exactly these two possible local limiting values. In particular f_h^*
is bounded and upper semicontinuous on each actual compact time path.
Portmanteau therefore gives pathwise

       limsup_n integral f_h dChat_n <= integral f_h^* dC.     (EJC5)

Expectation passes through the upper inequality. Indeed the integrals
are bounded by ||phi|| N_T Chat_n(T), and strong terminal L2 convergence
makes these products uniformly integrable, using N_T in L2. Combining
EJC3 with EJC5 proves

 integral h g_h^src phi d beta_src^I
                             <= E integral f_h^* dC.          (EJC6)

Using phi itself without its two-sided time envelope would be invalid
at a phase jump. EJC4 is the explicit correction for this issue.

## EJC4. Zero-age limit and a measure inequality

There are finitely many true source events on [0,T]. Therefore, as h
 decreases to zero, h T_h(t) tends to zero at every non-source time;
at a source time its physical right value tends to one and its left
value tends to zero. Consequently

 f_h^*(t) -> 1_{t is a true source time} phi(t,Z_t).             (EJC7)

This is also true at non-source phase jumps: both normalized tag limits
are zero there. The bound f_h^*<=||phi|| N_T is integrable against dC in
expectation, by PCA's L2 bound. C has mean measure supported in I and no
deterministic endpoint atom. EJC2, EJC6 and dominated convergence give

 integral phi m_0 d beta_src^I
            <= E sum_(tau true source in I) phi(tau,Z_tau)Delta C_tau.
                                                                    (EJC8)

Thus this is an inequality of finite Borel phase-time measures, not only
an inequality for their total masses.

## EJC5. Actual category coins give a pointwise upper bound

Let nu_C^ann be the part of C's jump characteristic measure carried by
actual all-annular phase jumps:

 nu_C^ann=E sum_(t in all-annular jumps in I)
                             Delta C_t delta_(t,Z_t).          (EJC9)

It is a submeasure of nu_C=beta_src^I. Conditional on the full phase path,
C and every Delta C_t are fixed, while the genuine category coins remain
independent with the true probabilities p. Hence the right side of EJC8
is the integral of phi p against nu_C^ann.

At all-annular phase jumps the incoming state is on the whole ordinary
graph, outside an expected-count null set, by predictable compensation.
Thus p can be written as the Borel POSTphase function

 p_src(t,x,v)=j(v-u(t,x))/k(t,x,u(t,x),v-u(t,x))                 (EJC10)

on the source support. The same equality holds for C-weighted annular
jumps because there are almost surely no exceptional annular jumps.
Writing theta_ann=d nu_C^ann/d beta_src^I, we obtain

       0<=m_0<=p_src theta_ann<=p_src<=1
                            beta_src^I-almost everywhere.    (EJC11)

This is a consequence of the actual pressure-age construction and actual
coin chronology. It does not identify m_0 with p_src, nor theta_ann with
one. In particular a positive entrance atom must be carried by simultaneous
annular phase jumps of the limiting clock; an arbitrary unrelated jump
component cannot pay it.

## EJC6. Quantitative jump energy and exact remaining obstruction

Taking phi=1 in EJC8 and applying Cauchy--Schwarz on the all-annular
jump measure gives

 (integral m_0 d beta_src^I)^2
       <= J_2 E sum_(0<t<=T) (Delta C_t)^2,                    (EJC12)

where the actual coefficient is

 J_2=E sum_(all-annular jumps in I) p_t^2
    =integral_I E integral_A j(w)^2/k(t,X_t,V_t,w) nu(dw)dt
    <=lambda |I|.                                            (EJC13)

All terms are finite. This explicitly ties a nonzero source entrance atom
to nonzero quadratic jump mass in the PCA limit. Any valid improvement of
PCA15 forcing this jump mass to zero would remove the source entrance atom
on the entire source measure.

The current estimates do not force that improvement. ARE's scalar optimum
has h g_h tending to p_src, and EJC11 still permits that value. A normalized
thin source likewise retains p divided by its rate, as in ARE4. No critical
logarithm is removed by declaring the new upper bound strict.

The construction also does not require beta_src to be dominated by the
ORIGINAL pressure measure. Indeed FDC/WCP can rule out that domination
on positive-density source sectors. C is obtained as a weak limit of
pressure-density clocks; its characteristic measure can acquire a new
singular component. The unresolved issue is exactly the atomic part of
that new clock, with EJC8--13 giving its source-sensitive cost.

Dependencies: PCA80508bd2bfe57a4a20364aa4d33358990e4c7e1e;
EAM's coherent kernel; RCT84762be07f8bfcf9c8ad2f42f0c3289ca86415af;
SCF's actual future-kernel comparison and ABR's independent-at-jump coins.
All limits are in the displayed order: fixed h, pressure age ell to zero,
then h to zero. No spatial receiving derivative is assumed.
