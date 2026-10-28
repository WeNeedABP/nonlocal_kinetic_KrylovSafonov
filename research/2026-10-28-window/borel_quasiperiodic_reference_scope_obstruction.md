# A Borel quasiperiodic phase representation can encode every radial kernel

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: elementary exact scope diagnostic following the log-periodic
entropy theorem. This is not a counterexample to the classical target.

The new LPE theorem uses actual repetitions of one coefficient label
at the geometric radii exp(a+jP). One cannot replace that hypothesis,
without additional regularity, by an arbitrary Borel field on a
higher-dimensional quasiperiodic phase torus.

Fix once and for all omega=(1,sqrt(2)) and define

    F(q)=(q mod 1, sqrt(2)q mod 1) in T^2.

This map is continuous and injective. Indeed F(q)=F(q') implies
q-q'=n and sqrt(2)n=m for integers n,m, hence n=m=0. Its restriction
to every compact interval [-N,N] is a homeomorphism onto a compact
set. Consequently the orbit

    C=F(R)=union_(N>=1) F([-N,N])

is Borel, and the inverse F^(-1):C->R is Borel. The orbit has Haar
measure zero: each compact piece is the image of a Lipschitz curve
and has zero two-dimensional measure. It is nevertheless dense.

Let k(z,theta,q) be ANY jointly Borel bounded radial-log coefficient,
with the desired evenness in theta and ellipticity bounds. Define

    A(z,theta,phi)=k(z,theta,F^(-1)(phi)) if phi in C,
                  lambda                    otherwise.

Then A is jointly Borel, has the same bound and symmetry, and

    k(z,theta,q)=A(z,theta,F(q))

for every q. Thus a two-frequency representation with this ONE fixed
irrational frequency vector imposes no restriction whatever on the
radial-log dependence, when the torus field is only Borel.

There is a second exact warning. As an L2 or L-infinity Haar equivalence
class on T^2, this A equals the constant lambda for every z,theta.
Evaluation along the orbit therefore cannot be defined from that
equivalence class. Any proposed posterior variance budget that integrates
A only against torus Haar measure would completely miss the original
kernel, which is evaluated entirely on the null orbit C. Such a budget
cannot be a substitute for LPE's valid one-dimensional disintegration.

By contrast, for the genuine period-P circle, q mod P covers the
one-dimensional phase space with the exact decomposition dq=da summed
over q=a+jP. Every phase label has the discrete repetitions used by
LPE, and there is no null-orbit ambiguity.

This diagnostic does not rule out extensions with a specified continuous
or quantitatively regular torus representative, or with an independently
randomized phase whose actual law is Haar. Those would be extra hypotheses
and require a new argument. It rules out treating arbitrary Borel
quasiperiodic notation alone as a larger controlled coefficient class.
