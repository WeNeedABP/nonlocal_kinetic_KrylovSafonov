# A power temporal-variation debt from original short-interval crossings

Date: 2026-11-04. Author: /root/counterexample.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: TVD. The positive crossing construction is inherited OSD;
the new consequence is a quantitative variation lower bound for the
same finite-alpha faithful spatial proxies.

## TVD1. Actual-law hypotheses and the claimed debt

Work in one spatial dimension with conservative actual predictable
increment-even stable kinetic laws at fixed 0<sigma<2 and fixed
positive bounds lambda,Lambda. Assume X'=V, no continuous velocity
martingale part, and zero symmetric-truncation drift. If the backward
convention is X'=-V, reflect V.

The initial bit I has both masses at least p_*>0. On a fixed horizon
[0,T], assume the uniform moment bound

    sup_(0<=s<=T) E(1+|X_s|+|V_s|)^beta <= M_beta,         (TVD1)

for some beta>0. This is supplied by the original sharp package for
any fixed beta<min(1,sigma). No first velocity moment is assumed.

Fix a closed time interval J=[a,b] inside (0,T), with 0<|J|<=1,
and a bounded nondegenerate spatial interval B. Let 0<=m(t,x)<=1
be jointly measurable and continuous in t on J for each x in B.
Set

    W_m(x)=Var_J m(.,x),
    A_m^t=integral_B W_m(x)dx,
    e_m=E integral_J 1_{X_t in B}|m(t,X_t)-I|dt.           (TVD2)

For continuous time sections, W_m is measurable by rational
partitions. Infinite variation is permitted.

There are constants c,C>0, depending only on the stable parameters,
the fixed moment/tag data, J and B, such that

    e_m >= c (1+A_m^t)^(-(3+2sigma)).                     (TVD3)

Here the right side is zero when A_m^t is infinite. Consequently,
for e_m>0,

    A_m^t >= c e_m^(-1/(3+2sigma)) - C.                  (TVD4)

Thus faithful proxies require power growth of temporal variation,
with no spatial variation or spatial derivative assumption.

## TVD2. Exact uniform short-interval occupation lower bound

For every [s,s+h] inside [0,T], with 0<h<=1, and every tag i, the
original tagged occupation obeys

    E[1_{I=i} integral_s^(s+h) 1_E(X_t)dt]
                     >= c_B h^(3+2sigma) Leb(E intersect B)   (TVD5)

for all Borel E. The constant is uniform in s,h and the admitted
actual laws satisfying (TVD1).

This is a quantitative specialization of the inherited OSD theorem,
not a new support construction. Its exact source, read completely, is

    ../2026-10-28-window/label_rigidity_original_law_spatial_domination.md
    40a62e217e9118f54d889d1f7dd9528051782d2c.

OSD4.4 gives, on a time interval of length h and an initial event A
of bounded phase and probability P(A)>0,

    kappa = P(A)c_*^2 h^2 L^(-1-2sigma)/4,                (TVD6)

where L is its large steering velocity. Here c_*>0 is fixed by
sigma,lambda,Lambda.

To apply it after s, choose R once so large that (TVD1) gives

    P(I=i, |X_s|<=R, |V_s|<=R) >= p_*/2                  (TVD7)

for every s and both i. For example Markov's inequality with
P(|X_s|+|V_s|>R)<=M_beta R^(-beta) suffices. The event in (TVD7)
is measurable at the new base time s. The future actual row retains
all its predictable stable bounds after this deterministic restart.

In OSD choose its cutoff ratio epsilon first, depending only on the
stable constants, and then set

    L=C_0/h.

A single sufficiently large C_0, depending only on R and B and
the stable constants, meets ALL of OSD's conditions for 0<h<=1:

- L>=16R;
- its upper large-jump hazard satisfies
  Q h <= C h (epsilon L)^(-sigma)
       = C epsilon^(-sigma) C_0^(-sigma) h^(1+sigma)<=2;
- its midpoint and terminal position bounds,
  R-5Lh/16 and -R+41Lh/128, lie below and above B.

The two sequential original steering events consequently have
conditional probability at least

    p_L^2,        p_L=c_* h L^(-sigma),

and on their final monotone segment the speed is between 2L and 4L.
These are the inherited OSD2--4 statements with exactly their
sequential conditional payment; a global rare-event subtraction
has not replaced that argument.

Substitute L=C_0/h and (TVD7) into (TVD6):

    kappa >= (p_* c_*^2 / (8 C_0^(1+2sigma))) h^(3+2sigma).

This proves (TVD5). The original population has not been reweighted
or altered. Only its time-erased occupation within the specific
short interval appears; no same-time density is claimed.

## TVD3. Partition time and retain the spatial selection exactly

Let A=A_m^t<infinity and define

    G={x in B:W_m(x)<=2A/|B|}.

This has Lebesgue measure at least |B|/2, with the zero-variation
case interpreted directly. Put

    N=1+ceil(16A/|B|),       h=|J|/N,

and partition J into N equal closed time intervals J_j. Their
overlapping endpoints have zero occupation because the time
marginal is dt.

For each x in G, the sum of the temporal variations on the cells
is at most W_m(x). At least one cell has variation, hence
oscillation, at most

    W_m(x)/N <= 1/8.

On that cell one of the tags i satisfies

    |m(t,x)-i|>=1/4        for ALL t in that cell.         (TVD8)

Choose the first such pair (j,i) in a fixed finite ordering and call
the resulting spatial sets E_(j,i). They form a measurable disjoint
partition of G. Measurability follows from the continuity of the
time section: cell suprema/infima can be taken over rational times.

Apply (TVD5) on J_j to the fixed Borel set E_(j,i). Formula (TVD8)
gives

    E integral_(J_j) 1_{I=i,X_t in E_(j,i)}
                                  |m(t,X_t)-I|dt
              >= (c_B/4) h^(3+2sigma) Leb(E_(j,i)).

Sum over the finite pairs. The time cells are disjoint modulo
null endpoints and the tags are disjoint, so these contributions
are bounded above by the original total deficit e_m. Their spatial
sets partition G. Therefore

    e_m >= (c_B/4) h^(3+2sigma)|G|
         >= (c_B |B|/8) |J|^(3+2sigma) N^(-(3+2sigma)).

Since N<=2+16A/|B|, this is (TVD3), with constants depending only
on the displayed fixed data. Inverting proves (TVD4).

The measurable selection is over finitely many deterministic time
cells and tags. It never changes a future law and does not infer a
density for a selected crossing time. The full original occupation
lower bound (TVD5) is applied separately to each selected spatial
set.

## TVD4. Explicit consequence for the OLU common-profile averages

Use the original OLU sharp family and

    m_alpha(t,x)=|B_1|^(-1) integral_(B_1)
                                       b_alpha(t,x,v)dv,

with the clipped normalized classical common profile. These
functions take values in [0,1] and have continuous time sections
on every fixed interior rectangle once the sharp domain contains
it. Their laws satisfy the moment, tag, and actual-row hypotheses
uniformly on each fixed horizon.

The exact deficit estimate and its parameter choice are recorded
in VPD5:

    counter_faithful_proxy_spatial_variation_debt.md
    148e0ea29ca0fd471d4c6eb249db3a9e9c2660cd.

They come directly from OLU2.1 and its recording-count/moment
tails. For any fixed 0<beta<min(1,sigma), writing

    theta=beta/(1+sigma+beta)>0,

they give

    E integral_0^T |m_alpha(t,X_t)-I|dt
                      <= C [alpha log(2/alpha)]^theta.  (TVD9)

Insert this upper bound for e_m into (TVD4). On EVERY fixed
nonempty interior rectangle J x B with |J|<=1,

    integral_B Var_J m_alpha(.,x)dx
       >= c [alpha log(2/alpha)]^(-theta/(3+2sigma)) - C.  (TVD10)

In particular the temporal-only variation integral diverges at
least as a positive power of 1/alpha, up to the displayed logarithm.
For the locally W^(1,1) versions obtained from the individual
classical clipped profiles it equals
integral_(J x B) |partial_t m_alpha|.

This is stronger in this direction than merely excluding a
bounded spacetime BV subsequence. It remains a necessary condition
under the hypothetical sharp-failure package.

## TVD5. Provenance and the exact remaining obstruction

The qualitative no-ordinary-temporal-trace conclusion was already
proved in OSD6 and in the inherited TEO note

    ../2026-10-28-window/label_rigidity_temporal_everywhere_oscillation.md
    fa83c024b7e26805514716814da3db61c556df75,

read in full. TEO concerns the actual limiting binary representative
and forces both temporal colors to be dense for a.e. spatial point.
TVD does not reclassify that statement as new.

The new assertion here keeps a continuous finite-alpha spatial
proxy and its quantitative actual deficit. OSD's explicit original
crossing constant is specialized at h, then a finite time partition
converts it into (TVD3)--(TVD10). The exponent 3+2sigma comes from
two steering events and the reciprocal upper crossing speed, with
all three costs retained.

There is still no upper bound on this temporal variation derived
from the unrestricted kinetic equation. Tiny-amplitude or rapid
temporal oscillations can have large variation while remaining
consistent with a small positive Holder modulus. A general moving
Borel tag also need not have the continuous/BV temporal sections
used for the finite-alpha proxies.

The short-interval lower domination is time-erased. TVD does not
turn it into common spatial mass at one physical time, a Lebesgue
density of the joint occupation, or a density of crossing clocks.
Those remain separate central obligations.

The unrestricted exact target remains open.
