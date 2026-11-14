# Independent audit of the complete-current reference-kernel supersolution

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Audited source: **RKP v1**,
`notes/reference_kernel_supersolution_pays_complete_physical_current.md`,
Git blob `d2e192bdf1acc218c770f314434f07260a7b53a8`.

**Verdict: PASS in its stated scope.** The all-parameter frozen-row kernel
bound, the exact full physical receiving shift, its fixed-floor legality,
and the fixed structural age acceleration are valid. The result pays the
complete physical current through the lower reference-age face. It does
not pay the remaining terminal-ground dilation reaction or resolve the
target. No substantive correction to the audited source is required.

## 1. Inputs actually checked

I read RKP in full and reconstructed its proof against:

- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`:
  observation, exact full physical current, source/fine interfaces,
  age identity and terminal-ground reaction.
- LGR v1, `ea96b762f3e149070b11a179da878d81ca5f87e4`:
  logarithmic terminal weight, convolution mass, fixed-floor legality,
  fine budget, and the separately scoped reaction calibration.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`:
  exact stable density upper/lower bounds and the first two spatial
  derivative estimates used to construct the reference kernel.

The audit does not substitute a constant physical row, differentiate
the merely bounded original row, or import a variable-coefficient heat
kernel theorem.

## 2. Kernel estimates and the logarithmic incoming mass

For l=a^(1/sigma), integrating SVS's two-region bounds over db/b
gives, for j=0,1,2,

    |D^j K_a(y)|<=C_j(l+|y|)^(-d-j).

When |y|>=l, split at b=|y|^sigma: the lower-age piece is bounded
by |y|^(-d-j-sigma) times an age interval of length at most
|y|^sigma; the upper-age piece integrates b^(-(d+j)/sigma-1).
When |y|<=l, integrate only the central stable bound from a upward.
For the lower kernel bound, the single age interval
[max(a,|y|^sigma),2max(a,|y|^sigma)] has fixed logarithmic length
and stable density bounded below by c(l+|y|)^(-d). The stable lower
face also gives p_a/a>=c(l+|y|)^(-d-sigma).

In polar coordinates, on l<=|z|<=r/2 the lower kernel bound is
c|z|^(-d). Its integral is c log(r/(2l)); this holds in every d>=1.
This is positive incoming mass from the actual complete kernel,
not an assumed total mass for the nonintegrable K_a.

## 3. All parameter regions in the frozen-row inequality

Fix the actual sender v and receiver W, put y=W-v, and keep q(v,w)
frozen at that sender. Let f(v)=g(v)K_a(W-v).

If l<=1 and |y|<=K_*l, the Hessian on |w|<=l is bounded by
C g(v)l^(-d-2). Evenness pairs that inner physical integral and
bounds its negative part by C g(v)l^(-d-sigma). On |w|>l the
incoming term is nonnegative; the outgoing rate contributes the
same order. The lower bound for p_a/a pays this whole central region,
with a constant depending on the fixed K_*.

If r=|y|<=r_0 and r>=2l, pair the inner marks |w|<=r/2. The relative
ground bounds and the kernel derivatives give negative cost at most
C Lambda_0 g(v)r^(-d-sigma). The outgoing part of all outer marks
has the same bound. Retain outer incoming marks w=y-z with
l<=|z|<=r/2. They have r/2<=|w|<=3r/2, g(v+w)>=c g(v), and
q(v,w)>=lambda_0. Their contribution is at least

    c lambda_0 g(v)r^(-d-sigma) log(r/(2l)).

One fixed K_* makes this dominate the two negative costs whenever
r>=K_*l. Its possible large contrast dependence is structural and
is permitted. If K_*l exceeds r_0, the central region already covers
the entire small-|y| portion; there is no missing transition region.

If |y|>=r_0, pair only |w|<=r_0/2. On these marks
K_a(y-sw)/K_a(y) and its first two relative derivatives are bounded
uniformly in a. The ground has the same property. This costs CgK_a.
The remaining mark measure is finite, and only its outgoing part
needs an upper bound. Finally, l>=1 gives the same fixed-radius
argument for every y because the kernel's relative derivatives are
then uniformly bounded. These cases cover every a>0 and every y.

Therefore the audited inequality

    -L_q[g(v)K_a(W-v)]
       <=C_0 g(v)K_a(W-v)+(C_1/a)g(v)p_a(W-v)

holds with structural constants. The only physical ellipticity uses
are the upper bound in negative costs and the lower bound in the
specified positive incoming region. Full large receivers were not
deleted from the experiment.

## 4. Exact receiving shift and cutoff passage

At a positive physical cutoff, cancel the observation density against
the reciprocal weight in IRA11. In the incoming term make the exact
change W=v+w+y; in the outgoing term use W=v+y. Both now contain
the identical factor

    k(W)h(x+tau W+epsilon Z)|I-u(x+tau W+epsilon Z)|^2.

The remaining difference is

    g(v+w)K_a(W-v-w)-g(v)K_a(W-v),

multiplied by the SAME original coefficient q(t,x,v,w). This is
precisely the frozen-row action in RKP7. Neither q nor the actual
parent distribution has been translated. The posterior is held fixed
at the experiment under differentiation; no posterior refit appears
in this algebra.

At a fixed positive lower a floor, the first two relative kernel
derivatives and bounded-shift ratios give an absolute paired-small
majorant C_a g(v)K_a(W-v)|w|^2 for |w|<=1. Its W integral against k
is finite by IRA5 or LGR3. The original finite parent mass and
int_(|w|<=1)|w|^2nu(dw)<infinity finish the small-cutoff domination.

For |w|>1, integrate the nonnegative receiving term in W first.
Its K_a convolution against k is uniformly finite at the receiving
velocity; g(v+w) is bounded and the original large-mark measure is
finite. The outgoing term is treated similarly. Thus full Fubini and
the symmetric-PV passage are justified without integrating a Gaussian
shift constant over large physical marks. All constants needed only
for legality may depend on the fixed positive floor; the inequality's
constants C_0,C_1 do not.

Multiplication by the nonnegative common factor and integration proves
RKP8 for this experiment's own unrestricted posterior and its SAME
lower-age face.

## 5. Acceleration, source persistence and fine persistence

For a=A tau with fixed A>=1,

    partial_tau K_(A tau)=-p_(A tau)/tau,
    div_y(yK_(A tau))=sigma p_(A tau).

Thus the exact age/transport contribution remains
-(sigma+1)L_(A tau)/(tau z). The unchanged normalization contributes
R/(tau z), and the terminal-ground reaction is still -D_k/tau under
the new observation measure. RKP8 costs only
C_1 L_(A tau)/(A tau z), so a structural A absorbs that cost with
the displayed positive fraction of the lower face retained.

The original source strip has tau bounded above and away from zero.
In its compact source proof, choose a fixed reference-age interval
[B_0,2B_0] with B_0>AH. It lies inside every accelerated age mixture
on that strip and has a positive compact stable-density minimum.
The source floor remains predictor-uniform and positive; it may
depend on this fixed A, as allowed.

For every tau, K_(A tau)<=K_tau. Therefore the same nonnegative
classifier upper bound used in IRA or LGR pays the accelerated fine
experiment, irrespective of the changed posterior. The receiving
value upper bounds are inherited in the same way. This uses the
original classifier and parameter order, not a modulus for a new
Bellman field. No constant depending on the fine range is inserted
into the structural risk clock.

## 6. Scope after this audit

The complete physical current can be paid by a fixed fraction of the
accelerated lower-age face. The physical coefficient covariance need
not be given a separate sign for this route. RKP spends the physical
negative forms in obtaining this upper bound; a proof retaining some
of them is a further task.

The remaining signed terminal-ground reaction is not controlled by
this audit. LGR's frozen-prior calibration retains its stated scope,
and no native closure is inferred from it. The exact target remains
open until the required signed reaction/source-prefix estimate is
proved with the unchanged native chronology.
