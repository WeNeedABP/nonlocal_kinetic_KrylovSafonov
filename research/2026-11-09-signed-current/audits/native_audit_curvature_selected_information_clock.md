# Independent audit of curvature-selected mark information

Date: 2026-11-09 UTC. Reviewer: /root/native_regularization.
Candidate: ../notes/curvature_selected_mark_information_clock.md.
Exact candidate blob: bfd13423a1af65528770783aa64daa8212e48007.
Verdict: **NO GAP FOUND in the frozen algebra and stated conditional experiment lemma.**
The adaptive native experiment remains unproved.

## Inputs inspected

The entire candidate, CBR 5dd3b3572b229db29b7b87e036d95964a0d24507,
SFC e408d5a447d86aa2e26fb8b807dcd2c12fbe1967, VSW
83abcf0a852fb2d5de3db0c0ee7b8052f577771f, and PSR v2
b977412115d5499523cc2c73fcad1b98b5ebd48a were read. In particular PSR19
does assert increment-even bounded nonnegative receiving coefficients;
these are analytic receiving rows, not the physical row. VSW30 uses their
common finite Pearson mark measure and retains the true source penalty
with coefficient c_G/4. This matches the candidate's frozen setting.

## Algebra reconstructed

Writing U=u(1-u), c=U(eta1-eta0), and a=(1-u)eta0+u eta1,
the residual mark revelation has beta=u+c/a and revelation G=c squared/a.
Expanding both receiving squares, including the distinguished constant
floor channel, gives exactly

    J=G-2cd+(a+c0)e,       T=G-J=2cd-(a+c0)e.

The square completion CSM3 expands to C J-T. Since e>=d squared and
a<=M, each residual coefficient is nonnegative when C>=M/c0.
The sharpness mechanism is attainable within posterior values in (0,1):
take u=1/2, eta1=M, eta0=M-epsilon, so a tends to M and c tends to zero;
choose equal receiving increments d=c/(a+c0). Then T/J=a/c0 tends to M/c0.
Thus the stated sharp constant is not merely sufficient.

For the variant without subtracting the floor penalty in T, the remaining
quadratic coefficient is C c0-a-a/C. Its nonnegativity is exactly
c0 C squared>=a(C+1), giving the stated worst-case root at a=M.

The selector T_+/(C J) is in [0,1]. On its positive set,
pG=pT+T/C <=(1+1/C)T and T<=2M U|d|. Also
(sqrt(eta1)-sqrt(eta0)) squared <=(eta1-eta0) squared/a=G/U squared.
These establish CSM7 with the stated coefficient M+c0 and the independent
bound M. At absent-tag endpoints T is nonpositive and the zero-selector
convention is correct. The critical-point example has p=a/M=1/2 and
Hellinger intensity O(|w| to the fourth power), so finite information
does not imply finite selected counts.

## Scores and the conditional experiment

The same log-odds reconstruction as in the separate SMC audit proves CSM9.
A common independent Student convolution retains the genuine-copy relative
first and second derivatives by positivity. Integrating the resulting
min(|w| squared/ell squared,1) against the stable measure gives
C ell^(-sigma), hence C/tau at ell=tau^(1/sigma).
PSR13 transfers that upper bound to the finite Pearson reference measure.
This uses no score estimate after a history reveal.

For a binary experiment the exact Brier risk divided by u(1-u) is

    integral p0 p1/[(1-u)p0+u p1].

Cauchy--Schwarz against the unit-mass mixture proves the affinity-squared
lower bound in CSM12. For bounded finite-rate predictable intensities
defined on the SAME observed history, the geometric mean likelihood equals
the geometric-intensity likelihood times
exp[-one half integral(sqrt(lambda1)-sqrt(lambda0)) squared].
The latter intensity constructs a conservative law under the bounded
finite-rate truncation used in the proof. A deterministic pathwise upper
bound B for the action therefore gives affinity at least exp(-B/2).

The candidate expressly requires a pre-existing full history law and
consistent increasing cutoff sigma-fields before passing to infinite raw
counts. Under the stipulated uniform action bound, bounded-posterior
martingale convergence passes the risk floor. For unbounded rates a common
conservative localization, or an equivalent guarantee that the
geometric-intensity truncation has mass one, remains part of this stipulated
construction; it is not supplied by finite expected information alone.

## Scope retained

An actual readout-dependent selector can correlate observation noise with
latent phase after its past is revealed. A fresh independent selector can
instead change the current being represented. The candidate explicitly
states both issues and does not promote the frozen C/tau information bound
to a native adaptive-history bound. The conditional floor is valid only
after constructing the two conditional intensity laws on the same observed
history and verifying its deterministic action premise there.

There is no target resolution, new physical-law substitution, or completed
CRP potential derivative in the audited result.

