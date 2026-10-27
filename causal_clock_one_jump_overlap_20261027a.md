# A positive clock-averaged shooting lemma with one retained jump

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete one-dimensional finite-branch geometric lemma, author
checked; independent review requested. This is auxiliary to BCR/RSF and
CSO. It does not bound the full all-scale kinetic occupation overlap.

The new feature is that the observation/reset clock is unknown when the
acceptance decision is made. A fixed terminal clock can suffer RSF's
complete fold. Integrating a later clock permits a change of variables
that cancels the arbitrary branch partitions.

## CJO1. One retained proposal and a common initial interval

Let the starting positions obey `Delta=x_0-x_1>0`. Fix
`0<s_0<s_1`, a proposal time `0<=tau<s_0`, and a signed mark h.
The initial velocity law has a constant-density submeasure
`c_0 1_I(v) dv`, where I is an interval of length L. It may have
additional mass elsewhere, as does a common annular velocity law.

Condition on a common additive velocity-noise path and on this one
proposal and its auxiliary marks. Let `a_i(v) in {0,1}` be ANY Borel
acceptance functions of the initial velocity, different for the two
positions if the same state-dependent kernel so decides. They are fixed
before the later clock s is drawn: no dependence on that future s is
permitted. Suppose no further adaptive proposal is retained before s_1.
The actual projected position is then

\[
 F_i(s,v)=x_i-sv-(s-\tau)h a_i(v)+C_s,\qquad s\in[s_0,s_1],  \tag{CJO1.1}
\]

where the same additive contribution C_s occurs in both copies. It
does not affect their overlap. Write mu_i^s for the pushforward of the
constant-density submeasure, and `m(s)=||mu_0^s wedge mu_1^s||`.

Assume

\[
 \tau|h|\le\Delta/2,\qquad
 |h|\le{\Delta\over4}(s_0^{-1}-s_1^{-1}),\qquad
 L\ge2(\Delta/s_0+|h|).                                    \tag{CJO1.2}
\]

Then, with

\[
 J=[\Delta/s_1+|h|,\ \Delta/s_0-|h|],
\]

the exact lower bound is

\[
 \int_{s_0}^{s_1}m(s)\,ds
 \ge {c_0 Ls_0^2|J|\over6\Delta}
 \ge {c_0 Ls_0^2\over12}(s_0^{-1}-s_1^{-1})>0.              \tag{CJO1.3}
\]

For an independent clock density bounded below by w_0 on this interval,
multiply the right side by w_0. This is overlap at the SAME clock in
the two copies; time is integrated, not erased from a comparison of
different observation clocks. The result is uniform over all acceptance
functions and the conditioned common additive path.

## CJO2. Proof by the four branch pairs

Let `A_{i,b}={v:a_i(v)=b}`, `b=0,1`, so these sets partition the entire
initial-velocity line. On each branch, F_i has slope `-s`. Its image
density equals `c_0/s` on the corresponding image of `I intersect A_i,b`.
Thus the total density is `c_0 n_i(s,x)/s`, with
`n_i in {0,1,2}`. The elementary inequality

\[
                 \min(n_0,n_1)\ge n_0n_1/2
\]

and change of variable from x back to the first branch's v give

\[
 m(s)\ge {c_0\over2}\sum_{b,c=0}^1
 \int\mathbf1_{I\cap A_{0,b}}(v)
          \mathbf1_{I\cap A_{1,c}}(v-z_{bc}(s))\,dv,          \tag{CJO2.1}
\]

where the exact matching shift is

\[
 z_{bc}(s)={\Delta+\tau h(b-c)\over s}-h(b-c).                \tag{CJO2.2}
\]

All four maps are strictly decreasing. Their images contain J, since
their difference from `Delta/s` has magnitude at most |h|. Their inverse
Jacobians satisfy

\[
 \left|{ds\over dz}\right|
 ={s^2\over\Delta+\tau h(b-c)}
                     \ge {2s_0^2\over3\Delta}.              \tag{CJO2.3}
\]

Integrate (CJO2.1), change variables separately in the four nonnegative
terms, and restrict each z integral to the SAME J. The sum of the
resulting integrands is now exactly

\[
 \begin{split}
 &\sum_{b,c}\int
  \mathbf1_I(v)\mathbf1_I(v-z)
  \mathbf1_{A_{0,b}}(v)\mathbf1_{A_{1,c}}(v-z)\,dv\\
 &\hspace{35mm}=|I\cap(I+z)|\ge L/2.                         \tag{CJO2.4}
 \end{split}
\]

The branch domains no longer depend on the integration clock, which is
where causality is used. Combining the constants gives the first bound
in (CJO1.3). The assumed bound on |h| gives
`|J|>=Delta(s_0^{-1}-s_1^{-1})/2`, proving the second.

If a fixed whole-path bounded-noise event guarantees survival for every
initial velocity in I, the same argument applies to that event without
discarding any branch. Arbitrary initial-velocity-dependent survival
gates would destroy the partition identity unless their deleted mass
were separately controlled. No such gate is silently omitted here.

## CJO3. What survives for many retained proposals

Suppose all retained proposals precede s_0. On each finite branch b,

\[
 F_i(s,v)=x_i-s(v+A_{i,b})+B_{i,b}+C_s,
\]

where A is the sum of accepted velocity marks and B the sum of their
time-weighted marks. Assume every branch obeys
`|A_i,b|<=a`, `|B_i,b|<=b_0`, with `2b_0<=Delta/2`.
For a branch pair the shift is

\[
 z_{bc}(s)={\Delta+B_{0,b}-B_{1,c}\over s}
                                      -(A_{0,b}-A_{1,c}).    \tag{CJO3.1}
\]

Put `eta=2b_0/s_0+2a`, and assume the common interval

\[
 J_*=[\Delta/s_1+\eta,\ \Delta/s_0-\eta]
\]

has positive length and lies in `[-L/2,L/2]`. All inverse Jacobians
again have lower bound `2s_0^2/(3Delta)`. If there are at most M
branches in each copy, the same proof gives

\[
 \int_{s_0}^{s_1}m(s)\,ds
                  \ge {c_0 Ls_0^2|J_*|\over3M\Delta}.        \tag{CJO3.2}
\]

The partition cancellation itself is independent of M. More precisely,
for the actual image densities p_i,

\[
 \int_{s_0}^{s_1}\!\int s\,p_0(s,x)p_1(s,x)\,dx\,ds
               \ge {c_0^2Ls_0^2|J_*|\over3\Delta}.           \tag{CJO3.3}
\]

Only the conversion of this product to common mass spends M:
`min(n_0,n_1)>=n_0 n_1/M`. With N binary proposals the direct count is
`M<=2^N`. Stable upper bounds allow N to diverge as the microscopic
cutoff is removed, so (CJO3.2) is not an all-scale estimate.

## CJO4. Exact remaining multiplicity obligation

Small total jump variation controls a and b_0 and hence preserves the
common shift interval. It does NOT bound the number of preimages or
their conditional density. Piecewise translations can fold many fine
initial intervals into one small receiving interval while their total
displacement stays small. RSF gives a full-class one-clock version;
FVA gives an actual even upper-stable quantization construction when
the all-scale lower bound is omitted. Neither can be replaced by a
branchwise Jacobian argument.

One sufficient, presently unproved, replacement for M would be uniform
integrability of the product `p_0 p_1` on this conditioned clock-space
experiment. If `q=p_0+p_1` and its WEIGHTED product mass
`integral s p_0 p_1 1_{q>K}` is less than half the lower bound B in
(CJO3.3), then on `{q<=K}` use `p_0 p_1<=K min(p_0,p_1)` to obtain
`integral m(s) ds >= B/(2s_1 K)`. A uniform
`L^{2+epsilon}` bound for q would suffice, but no such bound follows
from the argument or from generic forward-law compactness. This is
only one sufficient bridge; a direct matching argument could be weaker
and more appropriate than imposing a density moment known nowhere here.

The original lower bound at every small increment scale may constrain
this particular causal multiplicity experiment, but no proof of that
constraint is supplied. Proposals inside the observation interval are
an additional issue: branch partitions then change with the observation
clock, so the simple cancellation in (CJO2.4) cannot be invoked on one
unchanged common interval. The note establishes the one-jump positive
lemma and the exact finite-branch extension, with both limitations kept.
