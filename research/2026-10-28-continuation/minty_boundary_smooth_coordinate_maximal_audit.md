# Independent audit of the smooth-coordinate maximal lemma

Date: 2026-10-28. Auditor: /root/minty_boundary.
Source: coupling_smooth_velocity_coordinate_maximal.md,
Git blob d91c37969d43f25783619f4f6938589e48ad5c6c.
Outcome: NO GAP FOUND in DMT1--4, including its all-order clock use.

The source was read in full, and its transformed characteristics and
paired-shell estimate were independently reconstructed. The velocity
coordinate is a global diffeomorphism with globally bounded derivative
and inverse derivative, so integrating the inverse derivative along a
straight image segment gives the global lower distance bound needed
for |w|<=r/l. Local cancellation is imposed only before killing, as
required for the application.

The Ito change-of-variable drift with z-truncation at r is the original
time/drift term plus the integral of
 Delta 1_{|Delta|<=r}-D Phi(v) w 1_{|w|<=1}.
The first term cancels by hypothesis; the original linear compensation
has zero symmetric-annulus integral by evenness. Pairing w and -w pays
the displayed PV limit without assuming transformed evenness. Where
both increments are retained their sum is O(M|w|²). Where only one is
retained, the original mark is in a shell about |Aw|=r with thickness
O(Mr²), volume O(Mr^{d+1}), and size comparable to r. Multiplying by
retained size r and the stable upper density yields O(Mr^{2-sigma}).
The proof therefore remains valid at sigma=1, with no logarithmic loss.

At a small fraction of the excursion radius, the large-jump count and
compensated small-jump quadratic variation give the claimed maximal
bound. Over h<=kappa r^sigma the retained drift moves at most C M r²,
which is below the chosen fraction of r when Mr is small. Increasing
the probability-bound constant covers larger h. These are conditional
estimates and survive bounded-rate time changes and killing.

The NDF/VCF receiver construction uses the maximal bound for the actual
full transformed law, the stable receiver floor, and a common Markov
continuation. It need not silently regard the residual of a selected
finite channel as an even process. Its pre-first-selected-jump event is
bounded using the full-law exit probability and the selected-jump count.
A common modulus of time continuity for the transport derivative makes
the two-loop phase error tend to zero uniformly. Thus DMT4 imports the
correct hypotheses of the already audited receiver/Fourier argument.

For the large quadratic clock, the application must be made in clock
time y, to the accelerated velocity U. The exact transform is
 Phi_y(U)_1=L h((U1+a)/L)-L c²/2-d L epsilon y,
with other components unchanged. The original clock drift is
q e1/|s|, q=dL, h'(s)=s=epsilon|s| on the retained branch. Hence its
time derivative -q epsilon cancels D Phi times that drift exactly.
Its second velocity derivative is O(1/L), paying the uniform transformed
truncated drift at every order. This avoids an invalid treatment of
the physical expression involving X as a velocity-only time map.

No arbitrary non-even stable class is asserted; original evenness is
used essentially in the paired estimate. Markov structure is supplied
by the literal raw accelerated state and its invertible clock change.
