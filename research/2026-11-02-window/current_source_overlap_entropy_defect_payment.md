# A genuine source--clock overlap pays a quantified part of the source entropy defect

Date: 2026-11-02. Author: /root/signed_current.
Status: conditional corollary of the actual RBE identity. The phase
overlap is an explicit additional premise. Even full overlap with the
present clock exponent pays only a fraction of the critical logarithm.

## OEP1. The actual overlap and its moment input

Use the one selected actual law, source, and tag in RBE. Fix a compact
time strip I and a fixed Borel restriction of the genuine POSTsource
phase measure. Denote that restricted measure by beta, and assume

                       0<M:=beta(total)<infinity.

The restriction is independent of h. Let A be an intrinsic nonnegative
continuous clock dominated by a fixed multiple of the actual positive
weighted partner clock. Its expected phase measure is nu_A. Suppose

                       beta<=L nu_A                 (OEP1)

for a finite constant L. This is an assertion about the actual phase
measures, not about their base projections, their narrow limits, or
the future continuation kernels alone.

Use the buffered whole-source moment scope of SCP3--4, including the
explicit earlier-birth face. It gives for the FULL ASP tag on I

                 E integral_I T_h(t)dA_t
                           <=C h^(eta-1)+C           (OEP2)

for some fixed 0<eta<1. One may instead take OEP2 directly as the
paid source-clock input. The whole-source moment extension and the
time buffers must not be dropped when invoking it.

## OEP2. Equality of the source germ and clock trace is legitimate here

RCT identifies the continuous-clock conditional tag mean with the
temporal trace of the ordinary posterior. SRG identifies the source
posttrace g_h^src with the same FUTURE phase-germ functional. On the
actual phase overlap OEP1, SCF's common conditional future kernel
therefore makes these two traces equal. Their whole past bridges are
not asserted to coincide.

Write g_h for that source trace. Conditional expectation at the
continuous clock, followed by OEP1 and OEP2, gives

 G_h:=integral g_h dbeta
        <=L integral b_(T_h)^A dnu_A
         =L E integral T_h dA
        <=C_L h^(eta-1)+C_L.                        (OEP3)

All measures and labels in this argument are the actual ones. In
particular this is not a generic contraction of an observation's
entropy loss. The source atom was first related to the continuous
clock through the genuine phase-overlap and future-germ identities.

## OEP3. A lower bound for the exact negative Bregman term

Put c=1/h and retain a=a_h(t,Z_pre) at a source. For
psi(r)=(1+r)log(1+r)-r, the function D_psi(x||y) is jointly convex
on x,y>=0: after adding one to both variables it is the usual
nonnegative relative-entropy perspective.

Jensen under beta/M gives

 integral D_psi(a+c||g_h) dbeta
   >=M D_psi(c+M^(-1)integral a dbeta || G_h/M).      (OEP4)

For large c, OEP3 makes G_h/M<c. Since D_psi(x||y) is increasing
in x when x>=y, the nonnegative incoming mean can be dropped in
this lower bound. Inserting OEP3 in its second argument, where the
divergence is decreasing until that argument reaches x, yields

 integral D_psi(a+c||g_h) dbeta
        >= M eta c log c-C_(L,M,eta) c.              (OEP5)

To check the coefficient directly, set y=C(1+c^(1-eta)). Then

 D_psi(c||y)=(1+c)log[(1+c)/(1+y)]-c+y
                         >=eta c log c-C'c.

No bound on the incoming a beyond nonnegativity was needed for this
lower estimate. Its actual source integrability follows from the
fixed-h Poisson moments, as in RBE.

## OEP4. What this improves, and what it still leaves

The exact source scalar in RBE is

 F_c(a,g)=c log[(1+g)/(1+a)]-D_psi(a||g).

Its negative terms can also be retained to give the direct bound

 integral F_c(a,g_h)dbeta
     <=c integral log(1+g_h)dbeta
     <=M c log(1+G_h/M)
     <=M(1-eta)c log c+C_(L,M,eta)c.                 (OEP6)

Thus OEP5 is a real, quantitatively specified payment of part of
RBE's negative source defect. If beta is the whole source measure,
it lowers the generic leading coefficient from M to M(1-eta).
For a source submeasure, the complementary source remains in RBE
with its own exact positive and negative terms; it is not discarded.

The result still grows like log(1/h)/h for the available eta<1.
It does NOT yield the required O(1/h) integrated-current bound.
The non-source reverse dissipation may contribute additional payment,
but no lower estimate sufficient for the rest of that logarithm has
been established here.

If only beta<<nu_A is known, restrict first to the fixed density
sets {d beta/d nu_A<=L}. The preceding assertions hold with their
restricted source mass M_L. Taking h down to zero for each fixed L,
then L up to infinity, recovers the corresponding leading-coefficient
statement. This order does not make the O(c) constants uniform in L
and does not supply a uniform full-source estimate.

Finally, a weak convergence of recent pressure phase measures toward
the source does not imply OEP1. Likewise, RCT's temporal trace alone
does not compare the mass of source sampling with continuous-clock
sampling. The overlap premise and its density, or an independent
source-germ bound replacing OEP3, remain substantive obligations.

There is a proved structural restriction on that premise for the
specific weighted pressure clock. FDC4 and WCP put its physical base
measure outside the set where the old spatial law has finite upper
density. A genuine source leaves the base (t,x) unchanged. Hence a
source cohort based in that finite-density set is SINGULAR to the
weighted pressure phase measure; FDC9 includes the positive-q source
sector in this assertion. OEP1 cannot hold for such a positive-mass
cohort with A dominated by that clock. Immediate pressure activity
AFTER a birth does not change this birth-phase support fact. This
scope restriction, also recorded in EAM4, does not alter the preceding
conditional estimate and does not settle overlap on the remaining
critical source sector.

The core version a79dfe31d5cd5e5d8321efcf2b6f64c7faad35e5 passed
the independent direct audit 672483437371104cfe9dd7d2b47487f8e872975c;
that audit separately checked and recorded this FDC limitation.

Dependencies: RBE, RCT, SRG, SCF/GCD's actual common future kernels,
and SCP's stated whole-source age payment. This conditional corollary
is not a new claim that the required source overlap exists.
