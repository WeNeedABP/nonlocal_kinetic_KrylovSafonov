# Physical proposal annuli suffice for the posterior proofs

Date: 2026-10-26. Derivation by `/root`, independently checked in
discussion by `/root/alternative_analysis`.
This is a simplification of the already audited OPE/SPE proof, not a
new dissipation theorem. It removes the directional Gaussian-clock
representation from that proof's necessary inputs.

Fix ONE existing SCI law and a physical increment annulus
A={a<|w|<b}, 0<a<b<infinity. Set
mu=Lambda integral_A |w|^(-d-sigma)dw.
Its original A jumps can be enriched by rejected ghost proposals so
the total candidate intensity is the constant mu. Given a candidate
increment distributed proportionally to nu on A, accept it with
probability K_epsilon(t,z,w)/(Lambda nu(w)); otherwise the phase stays
fixed. This probability includes lambda/Lambda below the SCI consistency
cutoff. The background keeps ALL original noise outside A.

Equivalently enrich the existing path by rejected candidates of
predictable density Lambda nu 1_A-K_epsilon 1_A. All these densities
are finite on A. The explicit SCI interlacing permits this augmentation
with fresh marks; the phase path law is unchanged. Recombining accepted
and rejected candidates has deterministic intensity and a Markov endpoint
channel. Its generator is exactly the original A contribution.
The annulus is symmetric and the original increment coefficient is
even, so this finite part creates no hidden compensation drift.

The normalized endpoint channel is

    M_A phi(z)=mu^(-1) integral_A K_epsilon(z,w) phi(z+(0,w))dw
           +[1-mu^(-1)integral_A K_epsilon(z,w)dw]phi(z).

It preserves L1 densities and is a contraction. The accepted part has
a velocity receiving density; the identity atom is already dominated
by the source density. Thus full positive phase densities, or KPF's
complete positive live velocity fibers after restriction to B_R, imply
the receiving absolute continuity required in OPE/SPE.

Suppressing the CANDIDATE clock, including its rejected events, defines
the same normalized no-event Markov background and O(d) short-time
operator comparison used in those proofs. The exact-one-candidate
triple-density formula and direct Pythagoras restriction apply without
change. Rejected candidates have zero limiting posterior square.
The accepted part contributes precisely

    integral p_r(z) integral_A K_epsilon(r,z,w)
                              |eta_r(z+w)-eta_r(z)|^2 dw dz,

restricted to live receivers in SPE. Ghost candidates after absorption
are self-loops. All absorbing exit information remains as in SPE.

Finally take nested physical annuli A_n={1/n<|w|<n}, n>=2.
They exhaust the ORIGINAL jump kernel on unchanged p,q,eta and the
same phase/absorbing-state law. Monotone convergence proves the same
full or interior posterior-energy inequality. The annulus proposal
rates may diverge; the final coefficient-one inequality does not.

Thus the posterior argument needs the explicit original SCI Markov law,
the elementary density/receiving interface, finite marked-channel
interlacing and conditional-expectation identities. Gaussian clocks
remain useful elsewhere but are not a load-bearing dependency here.
