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
