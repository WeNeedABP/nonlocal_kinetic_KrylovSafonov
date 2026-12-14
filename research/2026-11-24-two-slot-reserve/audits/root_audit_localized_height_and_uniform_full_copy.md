# Root audit: localized height repair and the complete Gaussian copy

Date: 24 November 2026 UTC. Author: /root.
Status: **NO_GAP_FOUND in the exact scopes stated below.**
This is an independent written reconstruction, not formal verification.

## Exact versions and audit boundary

LPH38: `notes/transfer_localized_height_repair_for_log_pair_geometry.md`,
blob `d527cc8e6e1f92bfb9af9eb7f935ad0dc4374041`.

BOE38: `notes/challenge_binary_output_entropy_and_uniform_history_copy.md`,
blob `0c6fc0b3b34379969213976cc59f6498e775619e`.

Dependencies separately read and checked are CPH38/BPH38, SPF38/CRI38
and CDF38 at the exact versions named in these notes. The root's
CPH, BPH, SPF/CRI audits are preserved alongside this file.
This review does not enlarge their declared hypotheses.

## 1. LPH: exact geometric and source reconstruction

The small-displacement estimate gives the uniform Bellman-value error
C(epsilon^(1/sigma)/rho)^a for 0<a<min(1,sigma). Here
rho=k^(-gamma), gamma<1/2, and epsilon=C k^(-sigma/2), so that error
tends to zero. The kinetic mollifier may be chosen after each fixed
finite collection of support and distance parameters. Its uniform
approximation and spatial Lipschitz bound preserve W0+W1<=0.

The positive cutoff threshold then confines the complete positive
color0 support to the two fixed rare/spectator islands. The two
opposite active values of W0 differ by at least 2d_*; its global
C/rho Lipschitz bound yields the asserted c rho separation at
every time, including points outside the initial cohort support.

For l(t)=l0+t l1 with independent l0,l1, a finite interval subtends
strictly less than pi in angle. Its closed double cone therefore has
an open complement. Choosing the spectator center on a direction
in that complement, with distance exceeding both island radii by a
fixed margin, excludes EVERY physical one-jump connection between
the two islands on the whole declared interval.

This exclusion is sufficient for the exact component source lemma.
At an active source of one component the other component and all
its physical receivers vanish; its time derivative also vanishes.
At a zero source of a smooth nonnegative component, its time and
space first derivatives vanish, and every receiving value is
nonnegative. Thus A_q0 u=q0 J_u>=delta J_u there. The construction
is smooth on an extended time interval, so endpoint one-sided
derivatives are not an exception to this argument. Separate positive
constant rescalings preserve the full-J inequality. No exterior
stable tail has been discarded in this splitting.

The native metric comparison follows explicitly from
d(Delta)>=c min(|Delta|,|Delta|^(1/(1+sigma))) and
|Pi_t Delta z|>=a_k |Delta z|. This proves the declared
r_k=c min(1,a_k rho) lower bound; it does not equate normalized
Euclidean distance with physical/native distance.

Multiplying only the rare underlying feature by 1-K_k/H gives
f0>=K_k on that component. If both opposite heights are below K_k,
the color0 point is in the spectator. The scalar cutoff's convex
chord bound and uniform value approximation force F at the two
points above 3/4 and below -3/4 respectively. The spectator bump
then differs by at least 3/4, so its C/R_s Lipschitz bound forces
separation c R_s. Taking R_s>=C/a_k makes their native separation
at least one. These two cases prove the exact logarithmic inequality
for all opposite active pairs.

Only the initial rare color0 mass is rescaled, costing CwK_k/H.
The polynomial-conditioning assumption makes K_k=O(log k);
otherwise the literal cost must be retained. Reapplying the exact
convex-power source identity preserves the original full J and
chain births. The claim is a synthetic capped-height correction.
It is not the original pre-cap common-solution construction, and
does not establish a macroscopic cohort birth.

## 2. BOE: conditional entropy for arbitrary source inputs

For 0<=t<=1, let a=t^(2/p), R=K(a mu)/P and g=R^p.
The source/output tilted measure N has density a R^(p-1)
relative to mu(dz)K(y-z)dy. The comparison measure with the same
source marginal is a B mu(dz)K(y-z)dy, where B=K(R^(p-1))>=1.
The CDF conditional-entropy argument gives

    D(N||Pi)=(1-p)H_g/p-int aB log B dmu
             <=(1-p)H_g/p.

It applies to arbitrary t; optimization is unnecessary. Sourcewise
conditional Jensen supplies the finiteness and permissible
subtractions, including at zero inputs by approximation.

For whitened Gaussian noise xi, the entropy inequality with
exp(|xi|^2/4) gives
E_N|xi|^2<=4D+2n(log 2)int Pg.
The logarithmic ratio gradient is the difference of the tilted
and base posterior noise means. Two Jensen inequalities and g<=1
therefore give

    p^2 int Pg (grad log R)^tensor2
      <=[8(1-p)H_g+(4log 2+2)npM] Sigma^(-1)
      <=[8(1-p)H_g+5npM] Sigma^(-1).

This verifies BOE's matrix constant and all p factors without
requiring a phase moment of mu.

The binary entropy criterion is exact: on E use -g log g<=1-g,
and on its complement use -g log g<=C_r g^r. Matching the two
masses in (3) and a vanishing g^r tail forces H_g to zero.

## 3. BOE: the complete common and spectator contributions

For the actual spectator component, the source penalty gives
L2 closeness to its native feature. Jensen's power-mean bound
and source monotonicity squeeze its output-power mass to the
spectator mass. Dividing by t0^2 is harmless since t0 tends to one.
The entire colored source is confined to a ball of radius o(D_s).
The Gaussian tail outside the D_s/4 output ball, followed by
Holder at exponent pr, has bound C exp(-c r D_s^2).
Thus the entropy criterion applies to the actual component,
without treating it as an independently optimized source.

For the actual common slot, its bounded full objective and fidelity
give the same output-power mass squeeze. The common source is
exactly zero on the larger spectator core. On the smaller output
core its colored output is bounded by K_(pSigma)(0)M
exp(-c R_s^2/p). Holder adds only a polynomial-volume factor raised
to pr; this is bounded because all declared distances are polynomial
in k=p^(-a). Its entire output-power entropy therefore vanishes too.
A native near-one estimate on the whole balanced prior would be
false; this proof never invokes it.

For A=A_r+A_s, the ratio-gradient is the convex combination of
the two component gradients with weights A_j/A. Multiplying
Jensen by P^(1-p)A^p and using A^(p-1)A_j<=A_j^p proves the exact
matrix mixture inequality. The full rare-component Fisher limit
uses only its shrinking support and the already established
high-power norm, not independent optimality. The common-output
local subintegral of the coupled color0 Fisher supplies the
matching lower limit. Upper and lower matrix bounds therefore
recover the entire two-slot Fisher, including unbounded outputs.

All constants and tail estimates are uniform on the fixed compact
covariance/age rectangle. A physical law depending on the
observer amplitude is permitted once that family's stated
concentration, fidelity, support, material and energy hypotheses
are verified. BOE alone does not construct that law.

## 4. Scope of the current conclusion

For the reference history already constructed in CRI, the full
copy now converges for every amplitude; amplitude selection is
unnecessary. The exact value endpoints and the full-tail chain
identity cancel that copy, while CkD controls material. This
proves only the stated integrated enhanced-current obstruction
on that history.

Applying the result to QSL or WCM requires those objectives'
OWN selected laws and their literal receiving-weight algebra.
Their original macroscopic birth and pre-cap origins remain
separate obligations. Neither LPH nor BOE establishes or refutes
the authoritative uniform classical Holder estimate.
