# A finite monotone Hamiltonian boundary has no noncritical density

Date: 2026-10-28. Author: /root/minty_boundary.
Status: conditional boundary theorem; independent audit requested.
The canonical Minty current is NOT known to have a finite Radon boundary.

## MBL1. Local monotone-level lemma

Let H be Lipschitz on a planar rectangle, with coordinates (s,eta), and
write a=H_s, b=H_eta. Assume a>=0 and b=0 almost everywhere on {a=0}.
Define

    C=(b_+, -a 1_{b>0})=1_{b>0}(b,-a).

Suppose mu=div C is a locally finite signed Radon measure. Then the
absolutely continuous part of mu vanishes on {a>0}, equivalently on
the noncritical set {grad H!=0}, up to ambient null sets:

    1_{a>0} mu_ac=0.                                    (MBL1.1)

No positivity of mu is assumed, and the conclusion does not concern
its possible density on the critical set.

## MBL2. Boundary disintegration is paid by Lipschitz regularity

Work in a smaller rectangle with finite boundary measure, retaining a
larger rectangle for compactly supported tests. For any smooth scalar
functions phi and psi, with psi compactly supported in the larger
rectangle, the Lipschitz product phi(H)psi is an admissible test for the
bounded current C and its finite measure divergence. Smooth convolution
justifies this as in MFR2. The pointwise cancellation C dot grad H=0
therefore gives

    integral phi(H) psi dmu
       = -integral phi(H) C dot grad psi ds deta.        (MBL2.1)

The right side is an absolutely continuous function of the level h
under coarea. It follows that H_#(psi mu) is absolutely continuous for
every such psi. Using a countable dense family of spatial tests shows
that |mu| gives zero mass to H^{-1}(N) for every Lebesgue-null level set
N, locally. Indeed the signed restriction of mu to H^{-1}(N) integrates
to zero against every compactly supported smooth psi and is therefore
zero. Thus mu admits a finite signed disintegration mu=integral mu_h dh.

Apply the inverse lemma IHL1 to H. For good s-endpoints alpha,beta set

    T(h,eta)=alpha+integral_alpha^beta 1_{H(s,eta)<h}ds.

Its eta derivative has no singular part because b=0 on {a=0}.
Consequently for almost every h the slice eta->T(h,eta) is locally
W^{1,1}, and on the active set

    Omega_h={eta:H(alpha,eta)<h<H(beta,eta)}

it parametrizes the noncritical level by the AC graph

    gamma_h(eta)=(T(h,eta),eta),
    T_eta=-(b/a)(gamma_h),
    theta_h=1_{b(gamma_h)>0} in {0,1}.

The one-dimensional vertical area formula, or ordinary coarea, gives
for the current on this level the vector measure

    -theta_h(eta) gamma_h'(eta) deta.                   (MBL2.2)

All ambient exceptional derivative sets are absent for almost every
level in this formula, by coarea. Equations (MBL2.1)--(MBL2.2), first
for a countable dense test family and then by continuity, show that
its distributional boundary is mu_h in the interior rectangle.

## MBL3. Binary multiplicity removes the ordinary level density

Fix a good h and an interval J compactly inside Omega_h whose graph
stays away from the s-endpoints. This can be done locally around every
point of the active graph since T(h,.) is continuous. Choose a smooth
cutoff zeta(s) equal to one on T(h,J), and test the level boundary with
psi(s,eta)=zeta(s)f(eta), f compactly supported in J. The boundary
identity becomes, up to its fixed orientation sign,

    integral_J theta_h f' deta = integral psi dmu_h.

The right side is bounded by ||f||_infinity times a locally finite
measure bound. Hence theta_h belongs to BV_loc(J). A one-dimensional
binary BV function has a purely jump derivative, so its derivative is
singular with respect to d eta. Testing arbitrary smooth psi then
identifies the level boundary on this graph with the pushforward of
that derivative. In particular mu_h has no density with respect to
arc length on the noncritical graph.

To transfer this conclusion back to ambient density, split mu into
its Lebesgue density g ds deta and a measure carried by an ambient
Lebesgue-null set Z. Coarea shows H1(Z intersect {H=h})=0 for almost
every h. On the noncritical part, the ordinary component disintegrates
as (g/|grad H|) H1 restricted to the level. Thus it cannot be canceled
by the singular ambient component or by a purely jump level boundary.
It follows that g=0 almost everywhere on {a>0}, proving (MBL1.1).
Local graph and rectangle exhaustion handles all interior points.

## MBL4. Conditional consequence for the actual hinge source

For the MAR Hamiltonian Htilde=P_1, a=DP11>=0 and b=DP12; positivity of
DP implies b=0 where a=0. Thus MBL1 applies if its canonical current
has a locally finite Radon boundary.

Under that additional premise, MFR identifies the boundary over every
differentiability point of U with the absolutely continuous lifted
physical source q(G) det DG. In HHE, q is absolutely continuous,
vanishes on the critical set, and avoids the nondifferentiability set
of U. Its lift is therefore carried by {a>0}. MBL1 forces that lift,
and hence q, to vanish. This contradicts HHE's positive original annular
source whenever that source has positive mass.

Accordingly the whole-graph HHE contradiction is reduced to ONE new
analytic premise: local finiteness of the canonical Minty boundary.
That premise has not been proved. Nor have the whole-graph and spatial
occupation-AC hypotheses been deduced from LSP's binary spatial label.
No unconditional graph exclusion or unrestricted Holder theorem is
claimed.
