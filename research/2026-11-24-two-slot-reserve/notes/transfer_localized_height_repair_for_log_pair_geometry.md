# A localized height correction pays logarithmic opposite-pair geometry

Date: 24 November 2026 UTC. Author: `/root/current_transfer`.
Identifier: **LPH38**, version 1.
Status: written conditional construction from BPH38; independent audit
requested. It imposes the stated logarithmic pair-height inequality while
preserving the full original source margin. It does not reconstruct the
entire original native cap construction or its prescribed cohort birth.

Inputs read and used: CPH38,
`transfer_controlled_patch_hitting_via_proposal_subsets.md`,
b48b983d9b7e14cb3318c50d77a151cad16e30b7; BPH38,
`transfer_bellman_patch_history_with_full_native_source.md`,
08c1d0cb5c46b3df78c78badaf64a3bfd22e706d; the terminal bump
construction in RPH38/RPF38, hashes 6cf874c54ccfe8565e95d61bbfd8880388170d3f
and 6e9ee5b79c484baa58a6db9da37e1278c12bb038; and NCF35,
6e9d78fadc0ca0422e358a267e57f2a5f27a593c, for the actual logarithmic
pair-height requirement and native phase gauge. CPH and BPH remain
written candidates pending their independent audits at this writing.

## 1. Geometry and the exact claim

Retain BPH's compact normalized interval I, actual constant reference
row q_0 and original coefficient 0<delta<=q_0. Let

    epsilon=C k^(-sigma/2), rho=k^-gamma, 0<gamma<1/2.

The terminal data have one rare positive bump at z_r of radius rho,
one positive spectator bump at z_s of radius R_s, and the negative
plateau at the common sources. Its smooth profile has

    Lip(F)<=C/rho, Lip(phi_s)<=C/R_s.                (G1)

The outer cutoff has no larger Lipschitz constant. All distances and
cutoffs will be finite at each fixed k.

Let Pi_t be the ACTUAL invertible linear map from these free normalized
phase coordinates to the phase coordinates in which the native gauge
is required. Affine common translations do not matter. Assume Pi_t is
continuous on I, and define

    a_k=inf_(t in I) s_min(Pi_t)>0,
    d_t(z,z')=(|Delta v|^8+|Delta x|^(8/(1+sigma)))^(1/8),
    (Delta x,Delta v)=Pi_t(z-z').                    (G2)

This keeps any genuine physical scale and age dependence explicit.
No normalized Euclidean distance is silently called native distance.
Fix the desired constants b>0 and C_*>0 of the logarithmic inequality.

For all sufficiently large k and H satisfying the inequalities below,
one can modify ONLY the rare component of the BPH color0 field so that
the resulting capped heights obey, for EVERY opposite active pair,

    f_0(t,z_0)+f_1(t,z_1)>=b log[1/d_t(z_0,z_1)]-C_* . (G3)

The modification preserves the smooth compact native features,
disjointness, the exact original A_(q_0)u_i>=delta J_ui source and
the unchanged VSL full powered J/B reference. Its added initial
own-fidelity cost is at most C w K_k/H, where

    K_k=1+b log(1/r_k),
    r_k=c min(1,a_k rho),                            (G4)

and c>0 is a sufficiently small fixed constant from the verified
active-set separation below. In particular K_k=O(log k) if
a_k>=c_0 k^-A for fixed A,c_0>0.

## 2. Uniform approximation and localization of the positive islands

For any a in (0,min(1,sigma)), CPH's uniform displacement bound gives

    sup_controls E|X|^a<=C epsilon^(a/sigma).

Because F is bounded and Lipschitz, for every auxiliary control and
every phase,

    |E F(z+X)-F(z)|
        <=C rho^-a E|X|^a
        <=C(epsilon^(1/sigma)/rho)^a=:e_k ->0.       (G5)

The same holds for -F and every starting time in the fixed extended
interval used in BPH. Taking the control infimum preserves this bound.
Choose the common kinetic mollifier after all finite cutoff distances
so its additional uniform error relative to F and -F is at most e_k.
This is possible: F is uniformly continuous and compactly supported,
and its near-identity affine translates converge uniformly to F.
Consequently the classical BPH envelope fields satisfy

    ||W_0-F||_infinity+||W_1+F||_infinity<=4e_k,
    Lip(W_i)<=C/rho,
    W_0+W_1<=0.                                    (G6)

The Lipschitz bound also follows directly by averaging BPH's common
Lipschitz bound under matrices uniformly close to the identity.

Let d_* be BPH's fixed positive cutoff threshold. For large k, if
u_0=phi(W_0)>0 then F>d_*/2>0. Thus the ENTIRE time-dependent
color0 support lies in the fixed union

    E_r=B_(2rho)(z_r), E_s=B_(2R_s)(z_s).            (G7)

The thresholds kill all smaller positive tails outside these islands.
Also, whenever u_0(t,z_0)>0 and u_1(t,z_1)>0,
W_0(z_0)>d_* and W_0(z_1)<-d_*. Hence (G6) proves the global
opposite-active-set separation

    |z_0-z_1|>=c_1 rho.                             (G8)

This is an exact support statement for the actual smooth fields at
every time, not a statement only about their initial atoms.

## 3. Put the spectator outside every physical one-jump connection

The closed double cone C_I={h l(t):t in I,h in R} has a nonempty
open complement. Indeed l(t)=l_0+t l_1 traces a compact segment
of directions with angular width strictly less than pi, because
l_0,l_1 are linearly independent and the parameter interval is finite.
Its opposite cone has the same width, leaving two nonempty gaps.

Choose a fixed unit direction e outside C_I and set z_s-z_r=D_s e.
After choosing R_s, take D_s so large that

    dist(D_s e,C_I)>4R_s+4rho.                      (G9)

Then no physical increment h l(t) connects E_r to E_s at ANY time
of the declared interval. This is stronger than merely placing the
spectator far away at the final physical direction. Its common-source
and outer-cutoff tail costs can simultaneously be made as small as
in RPH/RPF by increasing the same finite distance and outer cutoff.

Split u_0 smoothly into its two components u_r and u_s using a fixed
partition equal to one near E_r and zero near E_s. On the partition's
transition u_0 is identically zero, by (G7). Both components are smooth,
nonnegative and compactly supported.

**Component source lemma.** Each component separately satisfies

    A_(q_0)u_r>=delta J_(u_r),
    A_(q_0)u_s>=delta J_(u_s).                       (G10)

At an active source of one component, the other component vanishes
in a spacetime neighborhood and at EVERY physical receiver by (G9).
Its time derivative and full generator there are zero. Thus the original
source inequality and J are unchanged. At a zero source of a smooth
nonnegative component its time derivative is zero and all receiving
values are nonnegative; consequently A_(q_0)u=q_0 J_u>=delta J_u.
This also handles sources outside both supports and their boundaries.

More generally, the sum of these two components with any separate
nonnegative constant factors obeys the same full-J source. At an
active source the other component has no receiving contribution;
at a zero source the preceding nonnegative-receiver argument applies.
No small exterior term is needed: the no-connection condition gives
an EXACT vanishing of the cross component.

## 4. Native separation and the localized height change

For R=|(Delta x,Delta v)|, the native gauge in (G2) obeys

    d_0(Delta x,Delta v)>=c min(R,R^(1/(1+sigma))).

Combining this with (G8) and the least singular value a_k proves
d_t(z_0,z_1)>=r_k for all opposite active pairs, with r_k in (G4).
All age and anisotropic-coordinate losses are included in a_k.

Take H large enough that K_k/H is small, and define

    theta_k=1-K_k/H,
    u_0^new=theta_k u_r+u_s, u_1^new=u_1,
    f_i^new=H(1-u_i^new).                            (G11)

By (G10), the original full-J source survives unchanged. Disjointness
and the active supports are also unchanged. Applying VSL again gives
the original powered reference for v_i^new=(u_i^new)^alpha, with the
literal full B_i of these new underlying features.

At ANY active point of the rare component,

    f_0^new>=K_k,                                   (G12)

since u_r<=1. The spectator component is unchanged.

Choose R_s large enough that normalized separation c_s R_s implies
native distance at least one, uniformly in time. By (G2), taking
R_s>=C/a_k suffices, where C also absorbs the fixed bump shape.
Increase R_s further if its own fidelity tail needs a smaller bound.

## 5. Proof of the logarithmic pair-height inequality

Fix any opposite active pair. If either height is at least K_k,
then its sum is at least K_k. Since d_t>=r_k, (G4) gives (G3).

Otherwise both heights are below K_k. By (G12), the color0 point
must lie in the spectator component. Both underlying features exceed
1-K_k/H. Convexity of the scalar cutoff with phi(d_*)=0 and phi(1)=1
gives phi(s)<=(s-d_*)/(1-d_*) on [d_*,1]. Therefore their envelope
values are at least 1-C K_k/H. Together with (G6), for all large k
these inequalities imply, for example,

    F(z_0)>=3/4, F(z_1)<=-3/4.                      (G13)

At the spectator point, F=-1+2phi_s and the rare bump vanishes, so
phi_s(z_0)>=7/8. At the other point F>=-1+2phi_s, so
phi_s(z_1)<=1/8. By (G1), their phase separation is at least c_s R_s.
The chosen spectator radius gives d_t(z_0,z_1)>=1. The right side
of (G3) is then nonpositive, while both heights are nonnegative.
This completes the proof for EVERY opposite active pair.

The same argument works for any prescribed fixed logarithmic constants
b and C_*>0. No claim is made that it recreates the stronger original
unit-modulus inequality before capping, or identifies these synthetic
caps with a common classical solution of the authoritative target PDE.

## 6. Fidelity and full source resources after the correction

At the initial finite cohort prior, only the rare color0 mass, of size
O(w), receives the factor theta_k. Its powered own loss changes by
at most alpha K_k/H per unit mass. Thus

    D_in^new<=D_in^old+C w K_k/H.                    (G14)

The original reference source is still global, so its actual reference
law has the same full J_v, original B and quadratic-energy budgets
bounded by C D_in^new. The correction is not charged on the large
color0 spectator mass or on a posterior-reweighted population.

Suppose the native coordinate maps are polynomially conditioned,
a_k>=c k^-A, and use the optimized RPH or RPF radius. Then K_k=O(log k).
The required spectator radius and distance can be chosen polynomially
large in k, together with any prescribed finite polynomial tail accuracy.
With w=1/k and H=k^h, 1<h<e_sigma from BPH, (G14) gives

    H D_in^new<=H D_in^old+C log(k)/k ->0,
    k D_in^new<=k D_in^old+C log(k)/H ->0.           (G15)

Thus the localized logarithmic correction preserves the cheap history
scaling and all original reference curvature/birth resources.

The polynomial-conditioning premise is material. If the actual observer
age or coordinate map makes log(1/a_k) comparable to H, K_k need not
be O(log k), and the stated cheap parameter conclusion must be checked
again using the literal K_k. An arbitrary fine-age substitution is not
licensed by the normalized geometry alone.

## 7. What remains open

The added conclusion is precisely (G3), the logarithmic opposite-active
pair-height inequality used in the native fine-face argument, with the
original positive full-J source and full powered births retained.
This is a correction of the explicit geometric defect left in BPH's
uncorrected terminal patches, within the stated coordinate regime.

It still does not recover the complete pre-cap unit-modulus construction,
the original fixed coarse cohort birth and its actual history, or the
complete Gaussian current on the continuously evolved selected prior.
An actual raw-law construction can use the corrected global reference
profiles through the existing WCM interface, but its law cannot be
identified with the constant reference law or the atomic ZBS prior.
Those remaining obligations prevent any claim about the unrestricted
regularity target.
