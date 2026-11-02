# Exact logarithmic age-mixture values and the unpaid chronological recursion

Date: 2026-11-02. Author: `/root/stable_diagnostic`.
Status: same-source value identity and an explicit remaining age-current
obligation; independent audit requested. No entropy fraction is inferred
from a mass fraction.

## LAM1. One actual source, with an exact normalized age kernel

Use the SAME actual accepted birth weights b_r, whole population mu,
and exponential populations n_a, for all a in (0,1]. Thus

    Z_a(s)=sum_(r<=s) b_r a^(-1)exp(-(s-r)/a),
    a n_a<=mu,       mass(n_a(s))<=a_*.

Set L=log(1/h), for 0<h<exp(-2), and form the physical mixture

    n_[h](s)=(1/L) integral_h^1 n_a(s) da/a.          (LAM1)

Its source-age kernel is exactly

    k_h(u)=(1/L) integral_h^1 a^(-2)exp(-u/a)da
          =[exp(-u)-exp(-u/h)]/(L u), u>0,
    k_h(0)=(h^(-1)-1)/L.                            (LAM2)

It integrates to one on [0,infinity) and concentrates at zero as h
decreases to zero. This follows also by mixing the exponential age
probabilities: the normalized measure da/(L a) assigns vanishing mass
to every fixed interval [epsilon,1]. The actual source and physical
futures are unchanged.

For 0<theta<1 and ell=h^theta, the EXACT decomposition is

    n_[h]=theta n_[ell]+(1/L) integral_h^ell n_a da/a.

Consequently monotonicity and the attenuation inequality give only

    F(m,n_[h])>=theta F(m,n_[ell])
                             +theta mass(n_[ell])log theta. (LAM3)

This is the lower direction. The upper recursive estimate needed for
bounded fine entropy does not follow from this decomposition.

## LAM2. A small-mass addition can have a bounded entropy cost despite a large cap

For any common old measure m, positive n,b, with b<=K m, put
N=mass(n), B=mass(b). Joint convexity and homogeneity of the perspective
split the OLD measure into (1-epsilon)m and epsilon m, giving

    0<=F(m,n+b)-F(m,n)
       <=N log[1/(1-epsilon)]+B log(1+K/epsilon),   (LAM4)

for every 0<epsilon<1. Indeed the old-denominator decrease costs at
most N log[1/(1-epsilon)], and F(epsilon m,b)
<=B log(1+K/epsilon). This is different from pretending b has a
uniformly bounded latent ratio.

In particular B<=C/L, K<=C/(ell L), epsilon=1/L and ell=h^theta
make the right side bounded by C, uniformly in h and the common
observation. The large ratio alone is therefore not an obstruction
to an ENTROPY VALUE comparison.

## LAM3. The actual terminal Doob mixture reduces to a coarser age cutoff

Fix current s and terminal t=s+ell. The past part of the terminal
Doob numerator for Z_[h](t) is exactly

    P_(h,ell)(s)=(1/L) integral_h^1 exp(-ell/a)n_a(s)da/a. (LAM5)

Every term here is the actual original past population. The terminal
Doob future remainder beta satisfies beta<=a_*mu: apply the preserved
A compensator to each future exponential source and then mix. This
holds under the allowed actual future clock conditioning, and any
resampled auxiliary observation is common to all these measures.

Define the common core

    U=(1/L) integral_ell^1 exp(-ell/a)n_a da/a.

Then P_(h,ell)=U+b_young and theta n_[ell]=U+b_old, where

    b_young=(1/L) integral_h^ell exp(-ell/a)n_a da/a,
    b_old=(1/L) integral_ell^1[1-exp(-ell/a)]n_a da/a.

The uniform source mass bound and the actual caps a n_a<=mu give

    mass(b_young),mass(b_old)<=C a_*/L,
    b_young,b_old<=C mu/(ell L).                   (LAM6)

For example the young cap is bounded by
(ell L)^(-1) integral_1^(ell/h) exp(-u)du, and the old cap by
(ell/L) integral_ell^1 a^(-3)da. Their mass bounds use respectively
integral_1^infinity exp(-u)du/u and
integral_ell^1(ell/a)da/a, both bounded.

Apply LAM4 to each addition to U, whose mass is at most a_*. Apply
the fixed attenuation identity to theta n_[ell]. Finally add the
bounded future beta using DST, and replace the physical old measure
by the actual Doob old measure, whose relative addition is O(ell).
This proves the observation-uniform actual VALUE relation

    F_D,[h](s,s+ell)=theta F(m_s,n_[ell](s))+O(1),
                  ell=h^theta.                    (LAM7)

The two sides use the SAME observation at that s,ell. LAM7 is not a
comparison between different spatial resolutions. It does not change
the source, freeze a future continuation, or identify a mass fraction
with an entropy fraction. Its bounded error follows from the exact
small-mass split, not from the large latent cap alone.

## LAM4. The death term and the exact missing recursion

The physical mixture has the exact balance

    T n_[h]=C_[h]+k_h(0) S-D_[h],
    D_[h]=(1/L) integral_h^1 n_a da/a^2.            (LAM8)

In its entropy equation the death is
integral D_[h] log(1+n_[h]/m). It is NOT F_[h]/h, F_[h]/ell,
or a scalar multiple of the mixed entropy. The receiving source
coefficient is

    k_h(0)=(h^(-1)-1)/log(1/h),                    (LAM9)

which still diverges. Retaining age as a label preserves its separate
1/a death rates; hiding age requires the exact mixed perspective.
Neither operation permits replacing D_[h] by an average rate.

A bound of the form F_[h]<=theta F_[h^theta]+C, at the SAME fine
observation with uniform chronological costs, would be a useful
recursive gain. LAM3 gives the opposite inequality. LAM7 identifies
the genuine terminal value that such a recursion would need to
reach, but supplies no paid current face connecting F_[h] to it.
The source/death coefficient LAM9 and the actual signed transport
must still be handled together. Arbitrarily slow singular-source
entropy divergence does not itself pay that face.

## LAM5. The inherited transverse-source entropy escape is preserved

Specialize to the SAME fixed transverse compact-base source in TSE/RSE,
with base carrier E and positive source mass. Its exponential recent
base populations satisfy, at small a,

    N_a(E)<=C a+C exp(-h0/a),

with h0 fixed independently of a. On larger a the total mass bound
suffices. Therefore the logarithmic mixture obeys

    N_[h](E)
      <=(C/L) int_h^1 [a+exp(-h0/a)] da/a
      <=C'/L ->0.                                  (LAM10)

The constants can be enlarged to include the fixed larger-a interval.
The mixture's approximate-identity age kernel and the original actual
right-continuous postbirth paths imply that n_[h] converges narrowly
to the SAME receiving source. Its base measure is supported on E
and has positive mass. No source set, jump receiver or postbirth law
has changed in this argument.

Keep the rational velocity observation p_R fixed and the spatial
position exact. If the corresponding psi entropies were uniformly
bounded, their densities relative to the fixed observed whole measure
would be uniformly integrable. A weak-L1 subsequence would then have
zero mass on E by LAM10. Its narrow limit is the observed receiving
source, which has the original positive base mass on E, a contradiction.
Thus the actual fixed-R raw-position logarithmic-mixture entropy also
diverges. This uses the inherited TSE/RSE carrier and source hypotheses;
it is not a generic assertion for an arbitrary source. No rate of
divergence is supplied, and no spatial blur depending on h is inserted.

## LAM6. An exact nonlinear lower bound for the mixed death

At any common observation, write r_a=n_a/m, r=n_[h]/m and
d=D_[h]/m. The actual caps are 0<=a r_a<=1. With H=log(1/h),
put u=1/a and b(u)=a r_a. Positive Fubini gives pointwise

    H r=int_1^(1/h) b(u)du,
    H d=int_1^(1/h) u b(u)du,    0<=b<=1.

For a prescribed first mass z=Hr, the smallest first u moment is
obtained by filling the interval [1,1+z] at density one. Explicitly,
integrating (u-(1+z))[b(u)-1_[1,1+z](u)]>=0 and using equal
masses proves the minimization, without any regularity of b. Hence

    d>=r+(H/2)r^2.                                 (LAM11)

It follows that the exact entropy death satisfies

    int D_[h] log(1+r)
      >=int m [r+(H/2)r^2]log(1+r).                 (LAM12)

All Radon--Nikodym derivatives can be chosen jointly in age using
the original measurable path weights; the inequalities then hold
outside a common product-null set and pass through observation.
No age entropy or state-Markov hypothesis is involved.

The receiving source coefficient is nevertheless still
(h^(-1)-1)/H. Balancing that diverging source scale with the new
quadratic death would allow ratios of order 1/(H sqrt(h)); it does
not itself imply a uniform entropy bound. The actual signed current
and the upper same-observation recursion remain separate obligations.

There is an equivalent nonlinear coercivity in terms of the entropy
itself. Let F=H_psi(m,n_[h]) and N=mass(n_[h])>0. Under the probability
n_[h]/N put z=log(1+r). Since psi(r)<=r log(1+r), E z>=F/N.
The function g(z)=z(exp(z)-1) is increasing and convex on z>=0.
Jensen therefore proves

    int m r^2 log(1+r)
       =N E[g(z)]>=F[exp(F/N)-1].

Combined with LAM12 this gives the exact bound

    int D_[h] log(1+r)
       >=F+(H/2)F[exp(F/N)-1].                      (LAM13)

For N=0, F=0 and the assertion is trivial. The same calculation can
be made directly on a finite spacetime strip, with F and N the total
entropy and recent mass on that strip and D_[h] its full death measure.
No pointwise lower mass or age-entropy hypothesis is needed. This is
a nonlinear death estimate only: it introduces no bound for the actual
signed current or for the diverging receiving-source coefficient.

## LAM7. Exact future mass and the kernel's Hilbert energy scale

At ell=h^theta, the fraction of the mixed age kernel in [0,ell] is

    integral_0^ell k_h(u)du
      =(1/H) integral_h^1[1-exp(-ell/a)]da/a
      =1-theta+O(1/H).                              (LAM14)

The bounded error follows by replacing the bracket by 1_(a<ell):
the resulting two errors are exactly the bounded integrals used for
b_young and b_old in LAM6. This is a kernel-mass statement, not an
entropy fraction.

The squared time-kernel norm has the exact expression

    integral_0^infinity k_h(u)^2 du
      =(1/H^2) integral_h^1 integral_h^1 da db/[ab(a+b)]
      =(1/(h H^2)) integral_1^(1/h) integral_1^(1/h)
                                      dx dy/[xy(x+y)].

The last integral increases to 2 log 2: integrate in y to obtain
log(1+x)/x^2 and then integrate by parts in x. Consequently

    ||k_h||_2^2 ~ (2 log 2)/(h H^2).                (LAM15)

For ell=h^theta the same asymptotic holds with u restricted to [0,ell],
because k_h(u)<=1/(H u) makes the omitted squared tail at most
1/(H^2 ell)=o(1/(h H^2)).

These are the precise deterministic inputs for a future application
of PRV's Hilbert-source-rate argument to the age mixture. They suggest
a Palm energy budget C/(h H^2), while a bounded future heat value costs
C/ell through the independent full Gram. Such applications must still
retain the actual running source and the exact terminal weighted death.
No new current recursion is asserted by these kernel calculations.

## LAM8. The actual moving-lag Palm remainder has the improved energy budget

Use precisely PRV's original-history/A-source law, fresh B/REST
reclassification, retained full-horizon B time/q clock as the
intermediate conditioning, and final future-only coarsening. The
source and physical control do not read the fresh B/REST tags.
Let g_r be the bounded ACTUAL compensator rate of the accepted
birth weight, 0<=g_r<=a_*. It is the same rate for every age in LAM1.
Preservation of its compensator under the retained clock identifies
the future Doob remainder with the conditional running reward

    R_s^(s+ell)=E[int_s^(s+ell) k_h(s+ell-r)g_r dr
                                      | current history, full clock].

This is not a raw future birth-count payoff. Put
M_s(r)=E[g_r|current history at s, full clock] in the ONE Hilbert
space L2([0,T],dr). The bounded terminal source has squared norm
at most a_*^2 T, so martingale energy gives

    E sum_s int_0^T |Delta M_s(r)|^2dr<=a_*^2 T.

At a current jump s, the boundary times have Lebesgue measure zero,
and the moving-lag future-value jump satisfies

 |Delta R_s^(s+ell)|^2
   <=||k_h 1_[0,ell]||_2^2
                         int_s^(s+ell)|Delta M_s(r)|^2dr.

Summing the actual jumps and using that single Hilbert energy proves

    E sum_s |Delta R_s^(s+ell)|^2
       <=a_*^2 T ||k_h 1_[0,ell]||_2^2.            (LAM16)

PRV's exact fresh-seed B-to-REST identity transfers the post-value
to the same unmarked actual path with the current clock point deleted.
Its preserved REST compensator and selected-row domination then pay
the bare incoming Palm term by the right side of LAM16, up to the
same fixed row constant as PRV. Indeed its same-old psi Bregman is
at most one half the squared incoming ratio change, since
psi''(r)<=1. Common observation and the common coarsening to the
future-only clock preserve this positive Bregman upper bound.

Therefore for ell=h^theta the actual age-mixture bare Palm budget is

    C T ||k_h 1_[0,ell]||_2^2 <= C T/(h H^2).      (LAM17)

This proof retains PRV's full-history Campbell/Palm versions and its
finite-annulus exhaustion for infinite activity. It assumes no phase
Markov selection and no equality of conditional physical continuations
under different state fields. The paid term is exactly the bare Palm
future-source response; the mixed weighted death, receiving coefficient
and signed physical current remain the separate terms described above.
