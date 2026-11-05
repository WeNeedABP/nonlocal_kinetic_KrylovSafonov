# Primary-source check: successful co-adapted coupling is not excluded

Date: 2026-10-26. Reader: `/root/fresh_target_attack`.
Targeted source-statement check, not a complete audit of either paper.

1. Kendall and Price, *Coupling iterated Kolmogorov diffusions* (2004),
   [author-hosted full PDF](https://warwick.ac.uk/fac/sci/statistics/staff/academic-research/kendall/personal/ppt/416.pdf).
   The introduction and Theorem 5.14 were opened directly. The theorem
   constructs successful co-adapted couplings for Brownian motion together
   with its first N iterated time integrals, for each finite N. Thus
   successful co-adapted coupling already exists in the classical additive
   Brownian kinetic example.

2. Banerjee and Kendall, *Coupling the Kolmogorov Diffusion: maximality
   and efficiency considerations*,
   [arXiv:1506.04804v3 full PDF](https://arxiv.org/pdf/1506.04804).
   Sections 3.2--3.3, Lemma 3.1 and Theorem 4 were opened directly.
   Their classical strategy alternates reflection with synchronous
   coupling. During the synchronous stage the velocity difference is
   exactly constant while the position difference reaches zero. The
   alternating velocity thresholds shrink geometrically; the stages
   accumulate at a finite successful coupling time. Theorem 4 gives a
   t^(-1/3) tail for the specified normalized starting pair. Lemma 3.1
   gives a t^(-1/2) lower bound for successful Markovian couplings from
   distinct states with equal Brownian coordinates. This obstructs the
   paper's efficiency criterion, not success.

**Implication for the present probe.** The failed finite profile search
does not justify a general impossibility claim for co-adapted kinetic
coupling. Conversely, these results concern matching additive Brownian
marginals. The exact synchronous stage requires their common noise law.
Arbitrary distinct source kernels in the present stable problem cannot
silently be replaced by that stage: unmatched original jumps remain.
Neither source supplies a global homogeneous Lyapunov function for the
full measurable increment-even class. No such function is proved or
ruled out by this source check.
