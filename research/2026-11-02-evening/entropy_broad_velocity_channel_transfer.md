# A designed broad velocity channel transfers projected energy with a paid error

Date: 2 November 2026. Author: `/root/entropy_gate`.
Status: complete auxiliary derivation; independent audit requested.
This is a DIFFERENT full observation from SSD's original shear-mixture
kernel. It is valid for an actual genuinely velocity-stopped test
population, with its exit terms retained separately. It does not assert
the missing sign of SSD3 or a characteristic-amplitude trace.

## BVC1. A uniform posterior expansion for a bounded hidden velocity

Let mu be any finite positive hidden measure of mass at most one. Its
marks include `S,V,I`, with `S,V in R^d`, `|V|<=R`, and binary I.
No density of mu is assumed. Let p_a be the centered isotropic stable
density with exponent a and jump order sigma, and use independent noise
to observe

`Y=S+N_a`, `Z=V+N_c`, `a,c>0`.

Write theta(y)=E[I|Y=y], Theta(y,z)=E[I|Y=y,Z=z], and
`E(y,z)=Theta(y,z)-theta(y)`. Let p_Y and p_(Y,Z) be the corresponding
unnormalized densities. Assume

`delta=R c^(-1/sigma)<=delta_0`,                    (BVC1)

where delta_0 is a fixed small structural constant. All zero-mass cases
are interpreted as zero; otherwise the stable convolutions are positive.

The standard relative stable derivative bounds used in ISR imply
`|D^j p_c|<=C_j c^(-j/sigma)p_c` for `j<=3`. For completeness, the
third bound follows from the first and second ones without a new kernel
theorem: differentiate `p_c=p_(c/2)*p_(c/2)` twice in the first factor
and once in the second. Thus `|D^j log p_c|<=C_j c^(-j/sigma)` for
`1<=j<=3` as well.

Define the bounded hidden-velocity likelihood ratio

`ell_v(z)=p_c(z-v)/p_c(z)`.

The mean value theorem for log p_c and its first two derivatives gives,
uniformly in z and `|v|<=R`,

`|ell_v-1|<=C delta`,
`|D_z^j(ell_v-1)|<=C delta c^(-j/sigma)`, `j=1,2`. (BVC2)

The ratio itself is bounded above and below by structural positive
constants. If E_y denotes conditional expectation under the hidden
measure given Y=y, then

`Theta = E_y[I ell_V]/E_y[ell_V]`,
`E = {E_y[I(ell_V-1)]-theta E_y[ell_V-1]}
                          /{1+E_y[ell_V-1]}`.     (BVC3)

For any bounded hidden f, differentiation of its p_a-weighted conditional
expectation gives bounds `C_j a^(-j/sigma)||f||_infinity` for `j<=2`.
Applying these bounds to the two small functions in BVC3, and using
BVC2 for their z derivatives, proves

`|D_y^gamma D_z^zeta E(y,z)|
 <=C delta a^(-|gamma|/sigma)c^(-|zeta|/sigma)`,
`|gamma|+|zeta|<=2`.                               (BVC4)

This is an estimate for the DERIVATIVES of the posterior difference,
not an inference of energy convergence from L1 or L2 closeness alone.

There is also a useful pointwise binary refinement. Conditional on Y,
the covariance in BVC3 equals theta(1-theta) times the difference of
the two color-conditional likelihood means. Hence

`|E(y,z)|<=C delta theta(y)(1-theta(y))`.            (BVC5)

For every nonnegative chi(y)<=1, the additional observed information is
therefore bounded by

`integral chi(y) p_(Y,Z)(y,z) E(y,z)^2 dy dz
 <=C delta^2 integral chi(y)p_Y(y)theta(y)(1-theta(y))dy`.
                                                               (BVC6)

The left side is the actual conditional-variance debit between the two
observations. The receiving cutoff depends only on Y, so weighted
conditional orthogonality is exact.

## BVC2. Full physical vertical energy with the matched receiving cutoff

Let `nu(dw)=|w|^(-d-sigma)dw`. For a shear h>0 define the full diagonal
energy

`D_diag,chi = integral p_(Y,Z)(y,z) integral chi(y+h w)
             |Theta(y+h w,z+w)-Theta(y,z)|^2 nu(dw) dy dz`.

The projected spatial energy is

`D_Y,chi = integral p_Y(y) integral chi(y+u)
                  |theta(y+u)-theta(y)|^2 nu(du)dy`.

From BVC4, the difference E obeys

`|E(y+h w,z+w)-E(y,z)|
 <=C delta min{1, (h a^(-1/sigma)+c^(-1/sigma))|w|}`.

Integrating the square against the stable upper row gives

`integral p_(Y,Z) integral |Delta_(h w,w) E|^2 nu(dw)
 <=C delta^2(h^sigma/a+1/c)`.                      (BVC7)

This is the elementary radial integral of `min(1,l|w|)^2`; it is finite
for every `0<sigma<2`. Decomposing Theta=theta+E, integrating out z in
the theta term, and scaling `u=h w` prove

`D_diag,chi <=2 h^sigma D_Y,chi
                       +C delta^2(h^sigma/a+1/c)`. (BVC8)

In particular no prior factorization, phase absolute continuity, or
comparison of arbitrary full and projected energies is being assumed.
The derivative estimate BVC4 and the broad channel pay the comparison.
The same proof for the coordinate directions gives

`D_y,full,chi <=2 D_Y,chi+C delta^2/a`,
`D_z,full,chi <=C delta^2/c`.                       (BVC9)

Here the receiving cutoffs are respectively chi(y+u) and chi(y).
Multiplying nu by any actual row bounded above by Lambda nu multiplies
the corresponding upper bounds by Lambda, if only an energy upper
bound is required.

## BVC3. The entire actual-row response also transfers

Let the hidden row K_H(w) be arbitrary, increment-even, and bounded
above by `Lambda |w|^(-d-sigma)`. It may depend on all hidden marks.
Define the full information perspective response using the old readout
Theta and the physical displacement `(h w,w)`; define the projected
response using theta and displacement h w. Explicitly their difference
is the hidden-row generator of

`F_I(y,z)=2(I-theta(y))E(y,z)-E(y,z)^2`,             (BVC10)

averaged over the hidden state and its independent noises. These are
Fréchet responses at the one frozen hidden measure. At jump order at
least one the even centered second difference is used.

BVC4 and the relative derivative bounds for theta imply

`||F_I||_infinity<=C delta`,
`|D_(h w,w)^2 F_I|<=C delta
                  (h a^(-1/sigma)+c^(-1/sigma))^2 |w|^2`.

Splitting the centered generator at the reciprocal of the displayed
scale therefore proves

`|T_K,full-T_K,projected|
 <=C Lambda delta(h^sigma/a+1/c)`.                (BVC11)

This is a bound for the ENTIRE response difference, not merely its
coefficient-covariance term. Every actual small and large mark is kept.
For a smooth spatial cutoff chi_Q(y), multiply BVC10 by chi_Q before
the same calculation; the result is

`|T_K,full,chi-T_K,projected,chi|
 <=C Lambda delta(h^sigma/a+1/c+h^sigma Q^(-sigma))`. (BVC12)

No global relative score for the full two-channel kernel is asserted.
That score can have unfavorable joint tails. The proof instead applies
the even generator directly to the uniformly small posterior-perspective
difference, whose derivatives are controlled by BVC4.

## BVC4. An actual designed family with paid critical errors

Apply the frozen result to the surviving population of the ORIGINAL
law before a genuine velocity exit at R. Put S=X_t+hV_t and choose

`a(h)=B h^sigma`,
`c(h)=c_* h^(-m sigma)`, `0<m<1`,                  (BVC13)

with a fixed c_* large enough, or H small enough, to enforce BVC1.
Then delta is `C_R h^m`. In original phase coordinates this observation
is

`(Y-hZ,Z)=(X_t+N_a-hN_c, V_t+N_c)`.

Its velocity noise becomes broad as h decreases. Its physical position
noise still tends to zero because `h c(h)^(1/sigma)=c_*^(1/sigma)h^(1-m)`.
More directly, the outgoing observation Y alone has the HCT5 trace,
independently of c. Observing Z in addition can only reduce its risk.

The ASR6--7 theorem at this SAME a(h) pays the projected critical energy
and the weighted half-band debit, with the following explicit stopped-
population check. At each frozen observation the unnormalized alive
Bayes risk is at most the original risk: use the original posterior as
a trial estimator and then restrict its nonnegative squared error to
the alive population. Thus HCT's localized upper bound still applies.
In the actual killed risk equation the genuine post-exit receiver has
perspective `chi(Y)(I-theta(Y))^2>=0`; its removal contributes a
nonpositive sink to `D_A r_chi`. The wide-wedge balance retains the
average of this sink with the same nonpositive sign, so it is favorable
in ASR's upper bound for the positive debit. The fixed-measure amplitude
identities and derivative restart are unchanged. Alternatively its
absolute total can be kept, bounded by the finite exit measure times
`integral_0^H S^eta dh`; that is also a vanishing tail. This verifies
the ASR application without conditioning the physical row on survival
or inventing a new stopped-law martingale.

BVC8 therefore yields

`integral_(h0)^H integral_0^T S^eta D_diag,chi dt dh/h
 <=2 integral_(h0)^H integral_0^T
                  S^eta h^sigma D_Y,chi dt dh/h
   +C_(R,T) integral_0^H S^eta h^(2m) dh/h`.       (BVC14)

The extra `1/c` term is smaller and can be included in the displayed
constant for small h. Both terms are finite and have a uniform vanishing
H-tail in ASR's sharp window. Thus a genuine full-observation physical
vertical energy is paid for this DESIGNED two-channel family.

If `1-beta<eta<beta`, ASR's debit and HCT's risk also pay
`integral sqrt(r_chi e_chi) dt dh/h`. ISR6 applied to the actual
projected row K, followed by BVC12, then gives a finite, vanishing-tail
critical response integral

`integral_(h0)^H integral_0^T
                    |T_K,full,chi(t,h)| dt dh/h`. (BVC15)

The new response error is bounded by
`C_(R,T) integral_0^H h^m dh/h`; its receiving-cutoff correction is
smaller. This conclusion concerns the matched cutoff perspective.
For an information rather than risk perspective, ISR6 includes its
already paid localized mass term.

The independent noise-amplitude variation itself creates no hidden
velocity-channel debt: BVC9 gives

`|c'(h)| D_z,full,chi <=C delta^2/h`,               (BVC16)

which is integrable. The spatial variation has
`a'(h) D_y,full,chi <= C h^(sigma-1)D_Y,chi
                         +C delta^2/h`,
paid by ASR7 as well. With the independent channels, the exact global
information balance is

`D0 E_full = T_K,full+a'(h)D_y,full+c'(h)D_z,full`, (BVC17)

apart from the actual killed-population sink. Local versions keep the
usual `L chi` terms. Since `c'<0`, the last global term is favorable
for an upper information estimate, but BVC16 pays its absolute size too.
The ASR-based spatial-energy and response budgets asserted here are
the MATCHED-CUTOFF budgets above; the formal global identity BVC17
does not by itself pay its globally integrated `a' D_y,full` term.

All actual exit terms must be retained. The frozen current BVC11 uses
the full pre-exit row, including marks whose receiving velocity lies
outside the alive population. The killed-law equation removes those
actual post-exit receivers with its genuine sink; it does not silently
delete their marks. Bounded posterior perspectives give the customary
finite sink/face bounds. In the INFORMATION identity BVC17 the removed-
mass derivative is `-chi(2I Theta-Theta^2)`, which has no fixed sign
(in particular for I=0). If an exit measure has an atom, the exact
finite removal is evaluated by integrating this derivative along the
removal segment. This signed information sink is distinct from BVC4's
nonpositive RISK sink, whose squared-error perspective is nonnegative
along the entire removal segment. No new physical law has been
substituted.

## BVC5. What this does and does not resolve

This proves a concrete full-observation transfer for a deliberately
broad independent velocity channel. It does not transfer ASR energy to
SSD's original fixed shear-mixture kernel. It also does not give the
original characteristic-amplitude trace or a favorable sign for the
entire directed information balance: the spatial-noise removal term in
BVC17 is real and can carry positive information production. Finite
integrated production is not the required zero or contracting bound.

The full-row lower floor is preserved in actual applications, but the
transfer lemma itself uses only the stable upper row and evenness for
the response estimate. The unrestricted Hölder target remains open.
