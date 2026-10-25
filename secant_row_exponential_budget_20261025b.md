# Exponential row control for localized quantile secants

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: complete auxiliary candidate, author checked; separate review requested.
This strengthens QSE's total endpoint estimate to a weighted collision
budget. It does not construct the still-missing compensating primitive.

## SRE1. A rowwise exponential estimate

Let X:(0,M)->R be nondecreasing, with 0<M<infinity. For h>0 define

    W_h(a)=integral_0^M
      1_{0<|X(c)-X(a)|<h}|X(c)-X(a)|/|c-a| dc.

There are absolute constants C_0,C_1 such that

    integral_0^M exp(W_h(a)/(C_0 h)) da<=C_1 M.     (SRE1.1)

The diagonal is irrelevant. Equal spatial values have zero weight. No
regularity, support diameter or positive lower density is assumed.

### First restrict to one quantile interval of bounded spatial diameter

Let I=(a_0,a_1) be an interval of mass labels with oscillation of X on I
at most 3h. Write L=|I|. Its distributional derivative dX is a positive
measure of total mass at most 3h on I. For almost every a in I, Tonelli
gives

    W_I(a):=integral_I |X(c)-X(a)|/|c-a| dc
       <=integral_I log(L/|a-y|) dX(y).             (SRE1.2)

For y>a the exact inner integral is log((a_1-a)/(y-a)); for y<a it is
log((a-a_0)/(a-y)). Both are bounded by the displayed logarithm. Quantile
jumps are included by the Stieltjes measure. Values at their countably
many jump points do not affect the a integral.

Use Jensen with the subprobability dX/(3h), filling its missing mass with
a zero potential. For example,

    exp(W_I(a)/(6h))
       <=1+(1/(3h))integral_I (L/|a-y|)^(1/2)dX(y).

Uniformly in y in I,

    integral_I (L/|a-y|)^(1/2) da<=2 sqrt(2)L.

Hence integral_I exp(W_I/(6h)) da<=C L.

### A fixed spatial grid globalizes the estimate

Partition R into cells J_k=[kh,(k+1)h). When X(a) lies in J_k, every
receiving c counted by W_h(a) has X(c) in [(k-1)h,(k+2)h]. The preimage
I_k of that enlarged cell is a mass-label interval, and its X oscillation
is at most 3h. Therefore W_h(a)<=W_(I_k)(a). Integrate over the preimage
of J_k, use the interval bound, and sum k. Every mass label belongs to at
most three enlarged intervals (endpoint choices affect only an inessential
uniform multiplicity). Thus sum_k |I_k|<=C M, proving SRE1.1 with C_0=6
and an absolute C_1. Empty intervals are omitted; unbounded X is harmless.

## SRE2. A weighted entropy inequality

For every nonnegative measurable F on (0,M),

    integral W_h F da
       <=C h [integral F log(1+F) da+M].            (SRE2.1)

Extended integrals are allowed. Apply the elementary Young inequality
uv<=u log u-u+exp(v) with u=F and v=W_h/(C_0 h), integrate, and use
SRE1.1. This is stronger than multiplying QSE's total row bound by an
unavailable pointwise supremum of F.

If p>0, q>p, and

    F_a=E_(pi_a^N)(e^2+R_N^2)^(-p/2),
    D_a=E_(pi_a^N)(e^2+R_N^2)^(-q/2),

where R_N^2=sum_i|V_i-Vbar|^2 and Vbar=N^(-1)sum_i V_i,
then conditional Jensen gives F_a<=D_a^(p/q). Since
z^(p/q)log(1+z^(p/q))<=C_(p,q)(1+z), SRE2.1 gives, uniformly in e>0,

    integral W_h(a)F_a da<=C_(p,q)h integral(1+D_a)da. (SRE2.2)

The higher inverse power can be the dissipation supplied by CTT when its
hypotheses and enough iid copies are present. SRE2.2 is purely algebraic;
it does not itself prove that the physical-time integral of D_a is bounded.

## SRE3. Mixed-posterior inverse spreads reduce to same-base ones

For probability velocity laws pi and nu, choose k samples from pi and
N-k from nu, independently. For every p>0 and e>0,

    E_(pi^k tensor nu^(N-k))(e^2+R_N^2)^(-p/2)
       <=(k/N)E_(pi^N)(e^2+R_N^2)^(-p/2)
          +(1-k/N)E_(nu^N)(e^2+R_N^2)^(-p/2).     (SRE3.1)

Indeed the positive Gaussian-center/Laplace representation of inverse
spread turns the mixed expectation into a positive integral of
Q_pi^k Q_nu^(N-k). Weighted Young bounds this product by
(k/N)Q_pi^N+(1-k/N)Q_nu^N. Tonelli then proves SRE3.1. It remains true
after translating each entire posterior by any chosen finite center (in
particular its own mean when that mean exists), because the individual
same-base spreads are translation invariant; the mixed spread on the left
must then be formed from those translated laws as well.

Let K_h(a,c)=1_{0<|X(c)-X(a)|<h}|X(c)-X(a)|/|c-a|. Applying SRE3.1 to
any two-base mixed N-copy inverse expectation and then integrating K_h
over a<c gives an upper bound by integral W_h(a)F_a da. Consequently

    integral_(a<c) K_h(a,c)
       E_(pi_a^k tensor pi_c^(N-k))(e^2+R_N^2)^(-p/2) da dc
       <=C_(p,q) h integral(1+D_a)da.              (SRE3.2)

All constants are independent of h, e, the spatial density and the
posteriors. The bound uses the whole N-copy spread; it does not control
an inverse power of one pair difference by a many-copy spread.

## SRE4. Exact use and remaining requirement

The gradient of a critical N-copy power R_N^sigma naturally has an
absolute collision cost with homogeneity R_N^(-1), provided the test and
generator calculation are established. If a secant-normalized nonlocal
primitive has such a mixed N-copy cost, SRE3.2 with q>1 supplies an h factor
against a higher same-base inverse-spread dissipation. A small structural
h could then make that particular collision cost absorbable.

This is a conditional application, not a proof that the desired primitive
exists or that its transport has the necessary sign. Its exact transport,
normalization derivatives, endpoint values, and collision test still need
to be written. The open task is to construct that primitive so that it pays
the centered-posterior circulation in the current entropy route. The
exponential row estimate removes a genuine weighted-collision obstacle;
it does not remove the transport obligation by assertion.
