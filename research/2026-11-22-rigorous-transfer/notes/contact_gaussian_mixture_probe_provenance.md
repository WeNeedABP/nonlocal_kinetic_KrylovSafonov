# Gaussian-mixture exploratory probes: preserved scope and provenance

Date: 22 November 2026. Author: `/root/contact_envelope`.

Several terminal-only Gaussian-mixture screens were run before 17:08 UTC
in this window. Their raw terminal outputs and exact source snippets were
not saved as repository artifacts. The completed process identifiers were
81868, 83220 and 87823. They must not be presented as reproducible stored
experiments. The retained material conclusions have since been replaced
by complete analytic countertests, with independent audits.

The screens evaluated, for one common Gaussian prior, the sum of
`P*(a_i/P)^p`, its Gaussian copy Fisher, and the native source-posterior KL.
There were 250-trial random sweeps over small Gaussian mixtures, followed
by directed binary, positive-weight and rare-prior two-atom probes.
The exact original seed, complete parameter grids and numerical maxima
are not retained. No invented numerical results are supplied here.

The qualitative observations retained from those runs were:

1. Bounded-prior complementary binary sum screens did not reveal a
   violation of a Fisher/KL comparison. This is not a theorem, and no
   exhaustive-search claim is made.
2. Positive nonconstant weights revealed an individual-term failure.
   The complete proof is NFK35,
   `contact_nonbinary_sum_fisher_native_kl_countertest.md`,
   `e41102aea0e5afa3ab342e180449f5b55e4b3ff4`.
3. Tuning an exponentially rare binary prior revealed that even the
   individual indicator term can fail. The complete proof is BIF35,
   `contact_single_binary_sum_fisher_rare_prior_countertest.md`,
   `74d4d6b8a949b80941385d76acf87d30c29bc394`.
4. The later disjoint whole-sum, nonnegative-entropy repair was refuted
   analytically, rather than by relying on a random screen: DSK35,
   `contact_disjoint_sum_nonnegative_entropy_fisher_kl_countertest.md`,
   `ce16c94c24a63ed21241574b25c77dabbfa3e26e`.

`../scripts/contact_gaussian_mixture_fisher_kl_probe.py` is a NEW
reconstruction of the mathematical quantities and the directed families.
Its optional random mode uses 250 trials per requested p, with explicitly
recorded positions, log masses and weights. The default p values and seed
are newly chosen reproducibility settings, not asserted to be the lost
original settings. It was written for preservation and has not been
rerun to fill this research window. Any future output should be dated as
a new execution. Exact asymptotic proofs, not these exploratory probes,
support the research conclusions.

All of these are static Gaussian/current method tests. None constructs a
counterexample to the native two-height PDE, the true zero-birth history,
or the repository's target Hölder theorem.
