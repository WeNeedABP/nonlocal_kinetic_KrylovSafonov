# What the actual annular source adds to the small-mass heat correction

Date: 2026-11-02. Author: /root/signed_current.
Status: exact age-label inequalities and an actual source-conditioned
concentration bound; independent audit requested. These restrict a
realization of SMH8, but do not exclude every actual logarithmic example.

## ASI1. The exact positive chronological correction

Use the SAME actual source births and old count weight as LAM/SMH.
Let H=log(1/h), ell=h^theta, and choose

    0<ell<=1/4,  (3/2)ell<=l<=2ell,
    l(1/h-1)>=log 2.

On age u>=0 put

    p(u)=k_h(u+l),
    q(u)=theta k_ell(u)
        =[exp(-u)-exp(-u/ell)]/(H u),
    d(u)=q(u)-p(u).

The removable value at u=0 is understood. SMH's kernel order applies
because l>=ell/(1-ell), so d>=0. Denote the actual phase populations
weighted by p,q,d by n,q_pop,b, respectively. Thus q_pop=n+b, and
mass(b)<=C/H. No source or postbirth continuation is changed.

There is a structural c0>0 such that

    c0 q(u)<=p(u)<=q(u),        d(u)<=C p(u).           (ASI1)

For the lower bound, use

 p/q=exp(-l) [u/(u+l)]
       [1-exp(-(u+l)(1/h-1))]/[1-exp(-u(1/ell-1))].

The middle numerator is at least 1/2. If u<=ell use the upper bound
1-exp(-u(1/ell-1))<=u/ell; if u>=ell use its upper bound one.
Both cases give a fixed lower bound because l<=2ell. The age-zero
case follows by the same continuous limit.

The correction also has a useful lower bound. The inequality
1-exp(-z)>=z/(1+z) gives

    p/q <= [u+ell/(1-ell)]/(u+l).

Consequently, using the stipulated ell and l,

    d(u)>=ell q(u)/[6(u+l)]
                         >=(H ell/6) p(u)^2.         (ASI2)

For the last step, p(u)<=1/[H(u+l)] and q>=p.

The cumulative eligible birth weight is bounded by the actual old
weight G. Cauchy--Schwarz on those latent birth labels, and then under
phase projection and ANY common positive observation, therefore gives

    b m >= (H ell/6) n^2.                            (ASI3)

Here m is the original old population, observed in the same way.
Adding a positive old remainder preserves the inequality. It is not
asserted for a recent population with an unrelated future addition.
In particular

    integral n^2/m <=6 mass(b)/(H ell).               (ASI4)

This is genuine additional age structure beyond arbitrary static
triples. It does not by itself order their Gaussian Fisher increments.

## ASI2. A direct actual birth-mark concentration estimate

Use a fixed actual finite source channel whose conditional mark law
has a uniformly bounded one-dimensional marginal in every spatial
direction. The compact annular channel, and TSE's fixed transverse
restriction with its uniform positive normalizing mass, have this
property. Its accepted weighted birth rate is bounded by a_*.

Retain the actual upper-stable postbirth estimate from TSE5:

 P(sup_(0<=a<=u)|V_(r+a)-V_r|>delta | actual postbirth history)
                         <=C min(1,u delta^(-sigma)). (ASI5)

Fix a unit vector e, an interval I of length 2rho, and an actual birth
at time r. Let W be its mark, so V_r=V_(r-)+W. On the event in which
the displayed velocity increment stays below delta,

 |X_(r+u)-X_r-u(V_(r-)+W)|<=u delta.

Therefore, conditioning first on the actual prebirth history and then
using the actual postmark bound ASI5,

 P(e.X_(r+u) in I | prebirth history and source admission)
     <=C min(1,rho/u+delta)+C min(1,u delta^(-sigma)). (ASI6)

No independence of the future residual after changing W is used. The
good event only implies a deterministic interval condition on W; its
probability is bounded using the genuine admitted mark marginal. The
bad-event bound is uniform in the actual postbirth history and is then
integrated over that same mark law.

For sufficiently small u, take delta=u^(1/(1+sigma)). With
kappa=1/(1+sigma),

    P(e.X_(r+u) in I | source prehistory)
                         <=C min(1,rho/u+u^kappa).   (ASI7)

For older ages use the trivial bound one. This assertion concerns
the original postbirth process, including state-dependent feedback.

## ASI3. The logarithmic cohort cannot have one macroscopic fine cluster

Integrate ASI7 through the actual source-birth disintegration, using
its bounded accepted rate. This is a source-Palm bound followed by
the birth integration; a future endpoint event is not directly
inserted into a predictable compensator. For the actual n or q_pop
in ASI1, and 0<rho<=ell, it gives, uniformly in the interval center,

 n_s({e.x in I})+q_pop,s({e.x in I})
   <=C/H [1+(rho/ell)(1+log(ell/rho))]
   <=C/H.                                            (ASI8)

To check the integral, both kernels are at most C/(H ell) for u<=ell
and at most exp(-u)/(H u) for u>=ell. Integrating min(1,rho/u) over
the first interval gives rho[1+log(ell/rho)]; its tail costs C rho/ell.
The u^kappa term is integrable against du/(u+ell), and the fixed older
age tail costs C/H. The source's finite horizon and constants are fixed.

Independent common additive observation preserves this supremum over
intervals: average the same physical bound over translated intervals.
In particular it applies to the independent-clock physical population,
with any additional Student or Gaussian observation. It is not a claim
that a future-dependent Doob remainder has the same concentration.

The single macroscopic Gaussian recent cluster used in SMH8 cannot
simply be declared to be this actual logarithmic recent cohort at a
spatial resolution rho<=ell. It would violate ASI8 as H increases.
This is a concrete restriction on that proposed realization.

It does NOT prove a mass-only Fisher correction bound. Many small
clusters can obey ASI8, and the correction's distribution among them
matters. An arbitrary uniformly small perturbation of a ballistic mark
map can also concentrate onto a fine set; ASI6 is a concentration bound,
not a density or Jacobian estimate for the actual endpoint map.

## ASI4. Exact remaining source-sensitive interaction

RHM1 reduces the negative relative-Fisher increment to K(n,b), the
ordinary Fisher mixing of these two actual recent populations. The
source chronology now supplies ASI1--4 and ASI8. A closing improvement
must use their JOINT interaction, not just the total mass of b or a
single-cell bound for n.

In particular b<=C n alone still permits a static Gaussian logarithmic
mixing loss: a rare subpopulation of n can be b. Nor does the positive
latent quadratic relation alone establish Fisher monotonicity. The
saved diagnostic current_convex_label_fisher_probe.py finds a negative
increment even when the latent addition is exactly a positive multiple
of the square of the latent recent/old ratio. That numerical probe is
only a warning against a proposed algebraic implication; it is not a
rigorous counterexample or an actual kinetic law.

No actual constant-annulus example attaining the SMH8 logarithmic loss
has been constructed here. No theorem excluding all such examples has
been proved. The next concrete task is a signed integrated estimate for
K(n,b) or its binary-information heat loss that exploits the actual
source-conditioned transversality while retaining the fine physical
Student current and both endpoint terms.

## ASI5. Lower activity strengthens the source concentration to a power

The exact additional input is PTC5.2 in
research/2026-10-28-continuation/source_power_terminal_projection_concentration.md,
Git blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, with its two saved
independent audits. It holds after an actual deterministic or stopping
base time, for arbitrary initial laws and predictable increment-even
rows with the global lower and upper stable bounds. For a position
projection at elapsed time u it says

    sup_I P(e.X_(r+u) in I | actual postbirth history)
       <=C min(1,(rho/u^(1+1/sigma))^beta),          (ASI9)

where the interval radius is rho and beta>0 is structural. Averaging
over the actual admitted mark preserves this inequality. No Markov
property or conditional endpoint density is used. The independent
finite-tail completion in current_small_mark_completion_concentration.md
extends this same pure power to bounded-jump laws with a GLOBAL-IN-STATE
small-mark lower floor; its multiplicative constant is fixed on the
available horizon. A stopped law that loses that small-mark floor still
needs a separate localization argument.

Combine ASI9 with ASI7. Put r0=rho/u<=1, kappa=1/(1+sigma), and

    gamma=kappa beta/(kappa+beta/sigma)
          =sigma beta/[sigma+(1+sigma)beta]>0.

One may take beta<1, hence 0<gamma<1. If
u<=r0^(beta/(kappa+beta/sigma)), use ASI7 to bound the probability by
C(r0+r0^gamma)<=C r0^gamma. For larger u use ASI9 to obtain the same
bound. Thus the actual postbirth source law satisfies the uniform
ballistic-scale estimate

    sup_I P(e.X_(r+u) in I | actual source prehistory)
                         <=C min(1,(rho/u)^gamma).  (ASI10)

Constants absorb the fixed small-time cutoff in ASI7 and the bounded
available horizon. This interpolation was suggested independently by
/root; the proof here checks its exact conditional PTC premise.

Integrate ASI10 through the SAME source-Palm birth disintegration used
in ASI3. The kernel bounds C/[H(u+ell)] give, for 0<rho<=ell,

 n_s({e.x in I})+q_pop,s({e.x in I})
                   <=(C/H)(rho/ell)^gamma.          (ASI11)

Indeed the ranges (0,rho), (rho,ell), and (ell,T) cost respectively
C rho/(H ell), C rho^gamma ell^(-gamma)/H, and
C rho^gamma ell^(-gamma)/H. The last two integrals converge because
0<gamma<1. Independent additive common observations preserve ASI11
by translation and averaging, as before.

This is a quantitative restriction on all fine spatial clusters, not
only the single macroscopic cluster excluded in ASI3. It is still a
subunit power concentration estimate, not a density bound or a bound
for the joint recent-cohort Fisher interaction. The source/current
closure remains the obligation stated in ASI4.
