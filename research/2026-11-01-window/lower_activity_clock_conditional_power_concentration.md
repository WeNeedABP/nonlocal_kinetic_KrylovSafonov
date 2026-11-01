# Power concentration after retaining a complete selected Gaussian clock

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: complete auxiliary conditional extension; independent audit requested.
This extends the inherited audited PTC recursion to the exact enlarged
filtration in TGI and to a lower bound imposed only on small increments.
It supersedes CSA's constant-deficit bound for the same conditional law.
It does not give a density, overlap, or a raw mutual-information bound.

## CPC1. Retained law and statement

Fix a source time t0, a terminal T>t0, and the complete finite outer
Gaussian selected skeleton on [t0,T]. Condition also on the source
history. TGI2 preserves the remaining predictable compensator in this
enlarged filtration. Choose the outer channel as in UCD3, so this
remaining row is even and obeys

    (lambda/2)|w|^(-d-sigma)<=K_rem(t,w)
                         <=Lambda|w|^(-d-sigma), 0<|w|<R_*,

with the stable upper bound at all retained marks, no continuous
velocity martingale, and zero symmetric-truncation drift. The outer
jumps are now known finite deterministic jumps. They will be subtracted
from each scalar focal process; they are not treated as random remainder.

There are h_*>0, beta>0 and C<infinity, depending only on the structural
bounds and R_*, such that when T-t0<=h_*, the following holds for every
fixed (or source-history/outer-clock measurable) vectors A,B, not both
zero. Put

    g(u)=B+(T-u)A,
    mathcalA=integral_(t0)^T |g(u)|^sigma du.

Under almost every conditional law described above,

    sup_z P(|A.X_T+B.V_T-z|<=r | source history, outer clock)
          <=min(1,C (r/mathcalA^(1/sigma))^beta).      (CPC1)

The center z may be measurable in the retained labels. Constants are
uniform in their values and in the actual subsequent row response.
The proof below does not assume a frozen or additive remainder row.

## CPC2. Focal process and a uniform upper tail on every subinterval

Set Y_u=A.X_u+g(u).V_u. Kinetic integration by parts gives

    dY_u=g(u).dV_u.

Subtract the KNOWN outer focal jumps sum g(tau).W_tau and call the
result Ytilde. It has exactly the projected remaining compensator and
zero drift. Its deterministic operational clock is

    a(u)=integral_(t0)^u |g(v)|^sigma dv.

This clock is strictly increasing: the affine vector g can vanish at
at most one time unless A=B=0. Scalar projection of the stable UPPER
row and the usual symmetric small-/large-jump split give, for every
physical subinterval [u,v] and every q>0,

    P(sup_(u<=w<=v)|Ytilde_w-Ytilde_u|>q | enlarged F_u)
          <= C [a(v)-a(u)] q^(-sigma).                (CPC2)

The statement uses only the upper row; the compact lower cutoff is
irrelevant here. Localization handles the absence of global first
moments. Every intervening truncation drift vanishes by evenness.

## CPC3. Lower escape with a small-mark cutoff

Let h=v-u, M=max_(u<=w<=v)|g(w)|, and delta=a(v)-a(u). Since g is affine,
its maximum is at an endpoint. On a quarter interval adjacent to a
maximizing endpoint it has norm at least M/2. Indeed its affine
variation over that quarter is at most |g(v)-g(u)|/4<=M/2. Therefore

    c_sigma h M^sigma<=delta<=h M^sigma.             (CPC3)

Here and below M>0 for every nontrivial subinterval. Choose a small
fixed number a0>0 and let r0=(h/a0)^(1/sigma). Thin an ADDITIONAL fresh
finite Gaussian channel J_(r0) from the actual remaining row, below
half of its lower bound. When h<=h_* and h_* is chosen sufficiently
small, r0 is sufficiently small relative to R_* for its truncated
Gaussian mark density to have a uniform Gaussian concentration bound.
The extra channel has deterministic rate comparable to r0^(-sigma).

Condition on exactly one extra selected jump in the quarter identified
above and none elsewhere in [u,v]. Its probability is at least c a0,
uniformly in the enlarged incoming history. Given its time tau, its
focal jump g(tau).r0 G is scalar Gaussian, with truncation at |r0 G|<R_*;
its concentration on any interval of radius 2epsilon M r0 is at most
C epsilon. The factor M/2 lower bound and the truncated d-dimensional
Gaussian projection density give this estimate uniformly in direction.

The remaining focal displacement keeps its actual row and, by TGI2's
orthogonality argument for this additional finite clock, obeys CPC2
conditioned on the COMPLETE additional selected clock. Thus

    P(|remaining focal displacement|>epsilon M r0
                      | incoming history, additional clock)
        <= C delta/(epsilon M r0)^sigma
        <= C a0 epsilon^(-sigma).

Choose epsilon>0 so C epsilon<=1/4, then a0 sufficiently small so the
last bound is <=1/4. Their values stay fixed. The union bound on the
selected event gives structural p>0 such that, uniformly in every
incoming-history measurable target z,

    P(|Ytilde_v-z|<=epsilon M r0 | enlarged F_u)<=1-p.

By delta<=h M^sigma, epsilon M r0>=c0 delta^(1/sigma), where
c0=epsilon a0^(-1/sigma). Consequently the weaker-radius assertion

    P(|Ytilde_v-z|<=c0 delta^(1/sigma)|enlarged F_u)<=q0<1
                                                               (CPC4)

holds on EVERY physical subinterval of [t0,T]. All outer known jumps
were already subtracted. The actual row may depend on the selected
mark and on the entire physical past; only its compensator bounds and
the selected-clock orthogonality were used.

This is the point at which the small-mark cutoff must be checked.
It is h, not delta/|g(v)|^sigma, that controls r0. Even if g(v)=0 at
terminal time, r0=(h/a0)^(1/sigma)<= (h_*/a0)^(1/sigma) fits the cutoff.
The early/late quarter construction avoids division by a vanishing g.

## CPC4. The inherited concentration recursion applies verbatim

After the deterministic inverse clock change, Ytilde has the uniform
upper maximal bound C delta q^(-sigma) and the endpoint deficit CPC4
on every operational interval of length delta. Thus it satisfies the
two precise inputs PTC2 of the inherited audited theorem, with

    theta=c0^(-sigma),     delta=theta r^sigma,
    q=q0<1.

No scalar global lower kernel is being imported after the time change;
CPC3 proves directly the endpoint escape that PTC needs. The available
operational horizon is mathcalA. Every physical preimage of an interval
within it has length <=h_*, as required in CPC3.

For completeness, if Q(t,r) is the concentration function in this
operational law, condition at t'=t-theta r^sigma. The near ball of
radius Rr pays q0 and the j-th far annulus pays C R^(-sigma)2^(-j sigma)
by CPC2. Hence

    Q(t,r)<=q0 Q(t',Rr)
      +D R^(-sigma) sum_(j>=0)2^(-j sigma)Q(t',2^(j+1)Rr).

Choose R large so the coefficient at exponent zero is <1, then a
small 0<beta<sigma so

    2^(beta/sigma)[q0 R^beta
       +D 2^beta R^(beta-sigma)/(1-2^(beta-sigma))]<1.

Induction on the ratio bands r/t^(1/sigma) exactly as in PTC4 yields
Q(t,r)<=min(1,C(r/t^(1/sigma))^beta). Initial values are unrestricted.
At operational terminal time mathcalA, adding back the known outer
focal displacement only changes the target center, proving CPC1.

## CPC5. Exact specialization to TGI's spatial residual

For |A|=1 and B=0,

    mathcalA=(T-t0)^(sigma+1)/(sigma+1).

Thus the complete TGI source and both Gaussian marks can be retained,
and every scalar spatial projection has the bound

    sup_z P(|A.X_T-z|<=r | full source/skeleton)
          <=C min(1,(r/(T-t0)^(1+1/sigma))^beta).      (CPC5)

For TGI's h=a r_mark^sigma and residual R=X_T-y0, this reads

    sup_z P(|A.R/(h r_mark)-z|<=epsilon | full skeleton)
             <=C min(1,(epsilon/a^(1/sigma))^beta).   (CPC6)

It applies also with A the source normal n0, since that normal is
retained in the initial labels. Integrating the bound proves finite
conditional q-energy of each scalar projection for 0<q<beta, with
the expected natural-scale factor. These are uniform conditional
Frostman-type bounds, not bounds on mutual information between the
hidden innovation and the endpoint.

Different hidden innovations can still have mutually singular
NONATOMIC positive-dimensional conditional output laws satisfying
CPC6. Therefore this extension eliminates atomic and dimension-zero
coding fibers but leaves TGI's raw/noisy observation stability open.

## Sources and provenance

- source_power_terminal_projection_concentration.md, Git blob
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, and independent audit
  e186a2682c2534d91c2c9efce5d7206a1a6d5408 (28 October continuation).
  Their concentration-function recursion is retained; the present
  extension supplies its inputs under the new labels and cutoff.
- carrier_packing_two_gaussian_hidden_innovation.md, TGI1--2.
- lower_activity_tgi_upper_only_coding_diagnostic.md, UCD3.
- lower_activity_conditional_spatial_antiatoms.md: the simpler
  constant-deficit argument that CPC strengthens.
