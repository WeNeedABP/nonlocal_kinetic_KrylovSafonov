# The high-Lp patch obstruction can use one deterministic Borel kernel

Date: 2026-10-28. Author: /root/counterprobe.
Status: source-checked auxiliary strengthening; independent audit requested.
Dependencies: HLP and HLS at frozen blobs
448a25a6f758a90e2b65e20e5d66d95ed338e542 and
ef6e812718d24144ccf55dd2c7dd389838b408bc.
No change to their proofs or to the saved exact classical target.

## HLB1. Strengthened conclusion

The actual law in HLS can be chosen with a deterministic jointly Borel
coefficient kbar(t,x,v,w), even in w and satisfying lambda<=kbar<=Lambda
EVERYWHERE, such that its actual velocity compensator is
    kbar(t,X_t,V_(t-),w)|w|^(-1-sigma)dw dt.
Its initial phase law still has a C_c^infinity density. Its spatial
occupation still has a global L^q density for every q<2 and NO nonempty
open L^p patch inside (0,1) times (-1,1) for any p>p_*.

This uses superposition to construct a NEW actual law with the same
one-time phase marginals as HLS. It is not the false assertion that
conditioning the old compensator only on its current state preserves
that old path law. Neither Markov uniqueness nor any particular Markov
selection is asserted. The threshold is unchanged.

## HLB2. External theorem actually checked

Primary source: Michael Roeckner, Longjie Xie and Xicheng Zhang,
"Superposition principle for non-local Fokker-Planck-Kolmogorov operators,"
author-hosted preprint:
https://www.sfb1283.uni-bielefeld.de/preprints/sfb19096.pdf
(arXiv:1910.11022; publication DOI 10.1007/s00440-020-00985-8).

Checked Definition 1.1, Definition 1.3, Theorem 1.5 and condition (1.18),
printed pp. 3--6. In the theorem, a narrowly continuous probability solution
of the nonlocal forward equation has a cadlag martingale realization with
the same one-time marginals. The hypothesis bounds, uniformly in time and
state, diffusion plus small-jump second moment divided by 1+|z|^2, drift
divided by 1+|z|, and a logarithmically weighted large-jump integral.
The Levy measures may be degenerate; no density or ellipticity in the
ambient state dimension is assumed. We verify these quantities directly
below. We use the general large-jump condition (1.19), so do not need its
improved symmetric version (1.20).

This is the only external existence theorem added here. Its original
proof is not re-proved in this note.

## HLB3. A measurable state coefficient preserving the forward equation

Extend every HLS component after time 1 by the same independent
constant-a kinetic stable dynamics. Thus the mixed actual law is defined
on all finite horizons. Write its phase marginal as mu_t and its actual
predictable multiplier as k_t(w), retaining the hidden initial component
in the construction filtration for this step.

Let
    m(dw)=(1 wedge |w|^2)|w|^(-1-sigma)dw.
This is a finite symmetric measure on R. On time, phase and increment
space define the finite measures
    B(dt,dz,dw)=exp(-t)dt mu_t(dz)m(dw),
    G(dt,dz,dw)=exp(-t)dt E[k_t(w)delta_(Z_t)(dz)]m(dw).
The stable bounds give lambda B<=G<=Lambda B. A Borel Radon--Nikodym
version therefore supplies a multiplier kbar between lambda and Lambda
B-almost everywhere. Clip its arbitrary exceptional values to that
interval and symmetrize it in w:
    kbar(t,z,w) <- [kbar(t,z,w)+kbar(t,z,-w)]/2.
Because B is symmetric in w and G is symmetric by the actual evenness,
this changes none of the measure identities. Define its value at w=0
arbitrarily in [lambda,Lambda]. The result is jointly Borel, even, and
bounded as required at every point.

For any smooth compact phase test phi, its compensated velocity increment
is bounded by C_phi |w|^2 for |w|<=1 and by a constant for |w|>1.
Consequently the defining measure identity passes to its generator
integral by domination with m. It yields
    E integral_0^t integral [phi(Z_s+(0,w))-phi(Z_s)
                -1_(|w|<=1)w partial_v phi(Z_s)]k_s(w)nu(dw)ds
      =integral_0^t mu_s(Nbar_s phi)ds,
where Nbar uses kbar.

The transport term is unchanged. Hence
    mu_t(phi)=mu_0(phi)+integral_0^t mu_s(Lbar_s phi)ds,
    Lbar_t phi(x,v)=v partial_x phi(x,v)+Nbar_t phi(x,v).       (HLB3.1)
No inverse spatial or phase density is used. The arbitrary null-set version
of kbar does not affect this forward identity.

The marginals mu_t are narrowly continuous. Each original component has
no jump at a fixed deterministic time by the stable characteristic bound,
and so does their countable mixture. Its cadlag paths are therefore almost
surely continuous at each fixed t. Dominated convergence against bounded
continuous tests gives continuity of mu_t, with right continuity at zero.

## HLB4. Verification of the superposition growth hypotheses

Use ambient state z=(x,v) in R^2. The diffusion matrix is zero and the
drift is
    b(t,z)=(v,0).
The Levy measure in the ambient increment zeta=(zeta_x,zeta_v) is
    n_(t,z)(dzeta)
       =delta_0(dzeta_x) kbar(t,z,zeta_v)
                            |zeta_v|^(-1-sigma)dzeta_v.       (HLB4.1)
It is allowed to be concentrated on the vertical line.

Choose the source's fixed truncation radius ell=1/2. Replacing the
radius-one truncation in HLB3.1 by ell adds zero drift, since
integral_(ell<|w|<=1) w kbar(t,z,w)|w|^(-1-sigma)dw=0
by evenness. Thus the source's drift is exactly (v,0).

All its growth terms are uniformly finite:
    |b(t,z)|/(1+|z|)<=1,
    integral_(|zeta|<=ell)|zeta|^2 n_(t,z)(dzeta)
       <=2 Lambda ell^(2-sigma)/(2-sigma),
and
    integral_(|zeta|>ell)
        log(1+|zeta|/(1+|z|)) n_(t,z)(dzeta)
       <=2 Lambda integral_ell^infinity
                         log(1+r)r^(-1-sigma)dr < infinity.
The diffusion contribution is zero. Dividing the small second moment by
1+|z|^2 only improves its bound.

Definition 1.1's local integrability requirements also follow directly:
the drift is bounded on every compact state set, the small second moment
is uniformly bounded, and every jump-tail term with cutoff at least ell
is at most C ell^(-sigma). Thus its integrals over each finite time
interval against probability marginals are finite. Equation HLB3.1
is precisely the required weak forward identity.

Theorem 1.5 now gives a cadlag martingale law with exactly mu_t at every
deterministic time, including the same initial probability.

## HLB5. Why the new law is an actual kinetic law

The martingale problem here is the one for the explicitly specified
Levy-type operator Lbar on compact C^2 tests. Localized coordinate and
exponential tests identify its semimartingale characteristics: drift
(v,0), zero continuous martingale covariance, and jump compensator
n_(t,Z_(t-))(dzeta)dt. This is the usual local uniqueness of the
Levy--Khintchine characteristics; it involves no first moment of large
stable jumps. It can be checked after stopping in bounded phase boxes
and truncating jump sizes, then exhausting those cutoffs.

In particular all jumps are vertical, the position has zero continuous
martingale part, and its finite-variation characteristic is V_t dt.
Consequently
    X_t=X_0+integral_0^t V_s ds
pathwise. The velocity has the asserted actual stable compensator and
zero symmetric-truncation drift. The upper stable bound excludes fixed-
time velocity jumps. Replacing Z_t by (X_t,V_(t-)) in the dt compensator
therefore changes nothing.

The new law need not preserve the hidden component, the old conditional
path laws, or a previous filtration. Only its deterministic one-time phase
marginals were specified and preserved. This is sufficient: HLS's initial
smoothness and ALL its spatial occupation integrability/nonintegrability
claims depend only on those marginals.

## HLB6. Scope

The no-high-Lp-patch example is thus available even with one deterministic
Borel stable-comparable increment-even kernel of the same structural type
as the saved target's operator. It still concerns an adjoint actual law,
not a bounded classical backward solution. It does not supply a shared
two-tag kinetic law, an immutable spatial label, or the sharp failure
profiles required to refute the saved Holder statement. The local-L2
and small-supercritical-exponent questions remain open.

The external superposition input should be retained in any use of this
strengthening. HLP/HLS themselves remain fully valid without it.

