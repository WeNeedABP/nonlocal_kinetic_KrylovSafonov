# Broad velocity observation and projected entropy

Written by root, 25 October 2026. **Auxiliary calculations, self-checked;
not a proof of the target or UTA.** These calculations test a way of
retaining spatial entropy while deliberately allowing velocity concentration.
They do not assume that the original forward law has a density.

## BVE1 — Uniform recovery of projected entropy

Let mu be a probability measure on the spatial torus times R, with finite
second velocity moment M2. First convolve in x with any fixed smooth
strictly positive probability kernel. Call the resulting projected density
m(x). Convolve independently in velocity with the centered Gaussian G_L of
variance L>0, and call the resulting joint density p_L(x,v). Write
H(p)=integral p log p. Then

    H(m)-M2/(2L)
      <= H(p_L)+(1/2)log(2 pi e L) <= H(m).       (BVE1.1)

In particular the renormalized joint entropy tends to the projected entropy
as L tends to infinity, uniformly over all priors with the stated moment
bound. No velocity-density bound, and no regularity of the conditional
velocity laws, is needed.

Proof. Disintegrate the spatially smoothed prior as m(x)nu_x(du)dx.
The conditional density of the observation V=U+Z, Z~G_L independent,
is q_x=G_L*nu_x. Convexity of relative entropy under mixtures gives

    0 <= D(q_x || G_L) <= integral u^2 nu_x(du)/(2L).

For completeness, the upper bound follows by applying the pointwise
log-sum inequality to the mixture of translated Gaussians; each translation
has relative entropy u^2/(2L). The Gaussian logarithm and its second moment
give the identity

    H(q_x)+(1/2)log(2 pi e L)
       = D(q_x || G_L)-integral u^2 nu_x(du)/(2L).

Integrate against m. Spatial smoothing preserves M2. The entropy chain
rule now gives BVE1.1. Truncation of U and the same entropy bounds justify
the finite-second-moment case; alternatively the displayed relative
entropy integrals are finite directly by the mixture upper bound.

The torus and strictly positive spatial smoothing make H(m) finite and
remove spatial boundary terms. This is an observation lemma, not a claim
that an un-killed full stable law has finite second moment. For a killed
law in a bounded velocity region, normalizing its nonzero surviving mass
allows the lemma to be applied; evolution of that normalization must be
retained in any PDE application.

## BVE2 — Exact Gaussian cross-flux identity

For the same smoothed prior put Ubar(x,v)=E[U | x,V=v]. Differentiation of
the Gaussian gives

    partial_v log p_L = -(v-Ubar)/L.

Consequently

    L integral (partial_x p_L)(partial_v p_L)/p_L
       = integral (partial_x p_L) Ubar,             (BVE2.1)

and

    absolute value of BVE2.1
       <= sqrt(M2) sqrt(integral |partial_x p_L|^2/p_L).
                                                        (BVE2.2)

Indeed the term integral v partial_x p_L vanishes by periodicity, and
conditional Jensen gives integral p_L Ubar^2<=M2. Cauchy--Schwarz proves
the bound. The spatial smoothing ensures finite spatial Fisher information:
if the smoothing kernel is phi>0, Jensen bounds it by
integral |phi'|^2/phi. Thus the integration and differentiation above are
justified even for an initially singular joint measure.

This improves the naive bound sqrt(L) sqrt(F_x), but it supplies no decay
in L. In the formal broad-observation limit the right side of BVE2.1
is the projected compression flux integral j partial_x log m, where
j is the spatially smoothed first velocity moment. That flux is precisely
the term requiring control in a projected entropy proof. No limit of
these derivatives is used as an established estimate here.

## BVE3 — A correlated Gaussian does not create a free positive term

Let h>0. Take independent centered Gaussian noises eta and zeta of variances
L and D>0, respectively, and observe

    x = X-h eta+zeta,       v = U+eta.

The observation covariance is

    Sigma = [[h^2 L+D, -hL], [-hL, L]].

Put y=x+h v. The corresponding density has the exact form

    p(x,v)=q(x+h v,v),

where q is the product-Gaussian observation of (X+hU,U). Hence

    I_xv(p)=h I_xx(p)+J(q),
    J(q)=integral q_y q_v/q,

with all integrals taken over the spatial torus and R in velocity.
The change of variables has Jacobian one. For Gaussian convolution of
the transport equation, the commutator contributes

    -Sigma_xv partial_xx p-Sigma_vv partial_xv p
        = hL partial_xx p-L partial_xv p.

Its contribution to the negative entropy derivative is therefore

    hL I_xx(p)-L I_xv(p) = -L J(q).                (BVE3.1)

Thus the apparent positive spatial Fisher term cancels exactly after
expressing the correlated observation in its natural shear. The remaining
term is the same bounded-prior cross flux as in BVE2, now for the predictor
X+hU. It is not legitimate to retain hL I_xx while treating I_xv as the
independent-noise quantity J: they differ by exactly h I_xx.

This identity does not rule out a carefully designed auxiliary flow with
additional covariance derivatives and renormalized entropy. It does rule
out obtaining a projected entropy bound merely by sending L to infinity
in this correlated convolution and claiming a free hL spatial dissipation.
Both the auxiliary derivative terms and the actual kinetic compression
remain to be estimated. The unrestricted estimate is unresolved.
