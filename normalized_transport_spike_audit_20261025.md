# Whole review of the bounded-coherence transport spike

Reviewer: `/root/signed_flux`. Date: 2026-10-25.
Frozen source: `normalized_transport_spike_20261025.md`,
`2afdd57a9f41690558fd5aa6a0ac41bba9949a0e`.

Verdict: **NO_GAP_FOUND in the stated instantaneous obstruction.** This is
a written independent reconstruction, not formal verification. The reviewer
has shared the broader project discussion and supplied ARE's adaptive
transport identity, but did not author this three-group construction.
The entire source was read and checked, together with the plateau-profile
and actual killed-law interfaces in NDP/APC. No time-integrated obstruction
or target conclusion is endorsed.

## NTA1 — Exact torus calculation

Choose the group bumps so their pairwise differences stay in the plateau
within each group and outside the support between groups, uniformly for
all adaptive radii in a neighborhood of the initial mass. The velocity
group means are -1,0,1, regardless of the small within-group variance.
Therefore J=sum p_i^2, and r J_r=0 exactly at the initial law.

At constant m_0, the derivative of sum f_i^2/sum f_i is 2p_i-J.
Since the group transport derivatives integrate to -v_i m_0 p_i',

    E'_transport=-m_0 integral sum v_i(2p_i-J)p_i'
                 =m_0 integral J b_x.

The p_i p_i' integrals vanish separately. Writing c=cos(nx),s=sin(nx),
the linear oscillatory part of J is (epsilon/2)s; its quadratic part
is epsilon^2(2+sin(2nx)). Also b_x=n epsilon(2s-c).
The constant and quadratic parts give zero after integration. The linear
part gives pi n epsilon^2, hence T_n=n epsilon^2/2 after multiplying by
m_0=1/(2pi). Reversing the sine changes the sign. All probabilities,
velocity moments, and the pressure integral have bounds independent of n.

## NTA2 — Real-space localization and actual collision

For the real-space version, choose a fixed compact smooth mass envelope
and a cutoff chi supported strictly inside its flat positive interior.
Use epsilon chi cos(nx), epsilon chi sin(nx) in the probabilities.
The leading oscillatory term is a positive constant times
n epsilon^2 integral m chi^2. Derivatives of the envelope and chi are
bounded independently of n. Remaining nonzero-frequency integrals are
O(1) by integration by parts. Thus the leading nonzero linear growth
persists. The group widths may be chosen below the smallest adaptive
radius, and r_* below the intergroup separation, so the plateau identity
continues throughout this localization.

For a constant admissible stable kernel killed at its first jump larger
than one, the retained collision generator of the fixed-scale smooth
pair profile has a uniform bound. The scale stays bounded away from zero
at this initial law. The pair source is bounded by a constant times m^2,
and division by m in the normalized entropy leaves an integrable Cm.
Killing, normalization, and its adaptive-radius derivative are also
bounded by Cm; initially the profile-radius derivative is zero anyway.
Thus the actual collision and killing terms cannot cancel an O(n)
transport spike by a uniform instantaneous bound.

## NTA3 — Spatial smoothing and exact limitation

Periodized convolution by the even NDP kernel preserves the constant
mass and multiplies both trigonometric amplitudes by the same real
Fourier multiplier. At delta_n=n^(-2), this multiplier is
hat rho(1/n), which tends to one by integrability and normalization of
rho. Hence the exact spike persists for the explicitly convolved law.

For the localized real-space construction, approximate-identity estimates
on the scale n delta_n=1/n show that the convolved profiles differ by
o(1), while their high-frequency derivatives differ by o(n). This uses
dominated convergence of integral rho(z)min(2,|z|/n)dz and does not require
a finite first moment of the polynomial smoothing kernel. The same
nonzero leading coefficient therefore persists.

The example disproves only a uniform upper bound on T_delta(t) by the
displayed instantaneous pressure quantity. A bounded endpoint entropy
and rapid reversal on time scale 1/n are compatible with it. Nothing in
the source rules out a signed time-integrated estimate, a new interaction
functional, projected regularity, or the target Holder estimate.
