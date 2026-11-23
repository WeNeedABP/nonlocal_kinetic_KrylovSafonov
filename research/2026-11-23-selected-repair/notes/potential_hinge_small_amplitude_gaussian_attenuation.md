# A logarithmic attenuation in the full hinge physical loss

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **HGA37**.
Status: proved all-mark scalar refinement and scoped sharpness test;
independent audit requested. No native-history counterexample or
complete-current estimate is asserted.

## 1. Exact source and the retained sharper scalar bound

Use HPS37, `repair_hinge_full_physical_amplitude_score_bound.md`,
exact `bac7fefd83b3fa8a13a56a05e444b2670198c4dc`, read in full.
It retains the exact physical material/source completion before
bounding a receiving expression. Its P5 gives, for a sender hinge
amplitude 0<=p<=2 and normalized mark u=kappa w,

    T(u)>=-min(2p^2[exp(|u|^2/2)cosh(u.score)-1],8p).   (G1)

The coefficient p is the true first derivative amplitude. HPS
replaced G1 by C p min(|u|^2(1+|score|^2),1). Here we integrate
G1 more carefully. Every stable mark remains and none of the
separate favorable source is spent.

For p>0 put lambda(p)=1+log_+(1/p). At p=0 all following errors
are defined to be zero.

## 2. Uniform full-mark bound

There is C=C(d,sigma) such that

    int min(2p^2[exp(|u|^2/2)cosh(u.score)-1],8p)
                                      |u|^(-d-sigma)du
      <=C p[lambda(p)^(-sigma/2)
                       +|score|^sigma lambda(p)^(-sigma)]. (G2)

To prove this, set s=|score| and

    R=c lambda/(s+sqrt(lambda)),                       (G3)

with a sufficiently small fixed c. On |u|<=R,
|u|^2/2+s|u|<=lambda/2. The elementary estimate

    exp(B)cosh(A)-1<=C(B+A^2)exp(B+|A|), B>=0,

therefore bounds the core of the integral by

    C p^2 exp(lambda/2)(1+s^2)R^(2-sigma).

Now `(1+s^2)R^2<=C lambda^2`, and
`p exp(lambda/2)lambda^2` is uniformly bounded for 0<p<=2.
Thus this core is at most C p R^(-sigma). The entire exterior,
using the second term 8p in G1, is also at most C p R^(-sigma).
Finally G3 gives

    R^(-sigma)<=C[lambda^(-sigma/2)+s^sigma lambda^(-sigma)],

which proves G2. Both restrictions 0<sigma<2 are used: the
quadratic core is integrable at zero, and the full exterior is
integrable at infinity.

Returning to w contributes exactly kappa^sigma. HPS's complete
physical estimate consequently improves to

    Physical_current(q)
      >=(2/L)int mu(dz)int K(y-z)
                         sum_i p_i(eta+delta_src J_i)dy
        -C b kappa^sigma int mu(dz)int K(y-z) sum_i
            p_i[lambda(p_i)^(-sigma/2)
                        +|score|^sigma lambda(p_i)^(-sigma)]dy. (G4)

This holds for every admitted full even row on the same actual
law and at every positive Gaussian covariance, just as HPS. The
current includes its true material heights, all receiving values,
and inactive receiving births. The capped observer-copy term is
still separate and is not set to zero.

## 3. Exact old-pair form and what the improvement means

HPE's balanced pair has marginals K p_i mu. Thus the negative
majorant in G4 is exactly an old-pair clock with integrand

    kappa^sigma sum_(i=0,1)
       [lambda(p_i)^(-sigma/2)
                        +|score_i|^sigma lambda(p_i)^(-sigma)]. (G5)

There is no change of law, observer, or decision in this formula.
It improves HPS when the actual sender amplitudes are small, and
its noise-growth factor is damped by a second logarithmic power.
It does not give a uniform bound by the squared-risk mass. In
particular an amplitude near one on a rare high-noise packet has
lambda near one, so a generic relative-risk improvement does not
follow from G2 alone.

## 4. Sharp scalar order at zero score

The logarithmic first-power order in G2 is real at the scalar
receiving level. Take score=0, theta=0, a sender raw hinge p in
(0,1/4), and both receiving raw hinges x_+=x_-=1. These correspond
to nonnegative scalar heights h_sender/L=1-p and h_receiver=0.
The exact HPS scalar expression is

    T(u)=2exp(-|u|^2/2)+2p^2-4p.                       (G6)

For |u|>=sqrt(2log(2/p)) it is at most -c p. The negative part
of G6 therefore has full stable integral at least

    c p [log(2/p)]^(-sigma/2).                        (G7)

One may use this receiver choice on the displayed exterior and
keep unchanged receivers in a small-mark core; it respects the
scalar bounded-height conditions. This shows that the scalar
negative-part envelope cannot generally be replaced by a squared
amplitude p^2 times an Osgood logarithm. It does not construct a
native phase field, an actual Markov history, the balancing
posterior of a full experiment, or a source-feasible selected row.
The positive source and the whole covariance copy are not
included in this sharpness test.

## 5. The signed completion remains essential

On a negative-height repair mark the RAW second difference alone
has a stronger p^2-scale harmonic-mean lower bound. That statement
does not control the completed selected-row current: HCC contains
the signed term p_source c in addition to its raw value V(c).
For a binding negative-height comparator the sum uses
`Araw+p_source d`, with d<0. G1--G4 retain this material/source
completion through HPS. Dropping p_source c would incorrectly
turn the raw p^2 bound into a claimed full repair estimate.

The new result is the explicit attenuation G2/G4/G5, not a
resolution of the signed optimizer or removed-copy gate.
