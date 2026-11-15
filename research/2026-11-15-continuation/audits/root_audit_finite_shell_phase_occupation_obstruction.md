# Fresh scope audit of the finite-shell phase occupation obstruction

Date: 2026-11-15 UTC. Reviewer: /root.
Source: PVO v1, 741a402823f80794aa585c59a676a1a902fc6923.
Verdict: CHECKED / NO GAP FOUND in the stated uniform phase-law scope.

## Exact inputs and review scope

The reviewer read all of PVO, the complete Section 6 of
research/2026-10-28/AUDIT.md
(f86094a120c644f80c6bcbe84bd4f91f9aacf408), and RLO's complete
real finite-shell construction and maximal-estimate section
(26b7c0f7d7e7a2b22dad4939a4993b34905bcac7).
The finite-shell invariant-law construction is inherited from that
checked proof chain. This audit verifies PVO's NEW deduction and
its exact class binding; it is not labelled a fresh independent
proof of the entire historical singular-law construction.

The reviewer identified the inherited source at the author's
request but did not derive or write the finite-law set argument.

## 1. The inherited family has precisely the required scope

Section6.2 constructs, for every fixed 0<e<a and every stable
order, disjoint finite shells with the multiplier
a+e sum_j 1_shell_j(w) cos(n_j v).
The whole baseline remains outside the shells. Smooth finite
invariant circle probabilities exist; the stated lacunary
selection in Section6.3 makes them converge to a probability
carried by a Haar-null set. The positive microscopic bias only
requires e>0. It imposes no fixed positive lower threshold on
the contrast ratio e/a.

For each finite member this is CFR/WPI with xi_j=0,
zeta_j=n_j, theta_j=0. There is no terminal focus, spatial
frequency change, infinite coefficient, or glued row in PVO's
argument. The period normalization of nu changes only a common
structural scalar and does not affect the class or conclusion.

RLO2 constructs the real finite process before any limiting law.
Its circle projection started from compact representatives of
the invariant probability stays invariant. Adding X'=V and any
independent compact initial position leaves that assertion
unchanged. The initial velocity densities may depend on N and
need not be uniformly bounded; this matches the asserted
arbitrary-initial-probability scope.

## 2. Uniform confinement uses full tails correctly

The maximal estimate follows by excluding marks larger than R/2
with their uniform upper rate, and applying the L2 martingale
maximal inequality to the symmetrically compensated remaining
marks. Their quadratic rate is O(R^(2-sigma)); evenness removes
the annular drift. The proof does not assume a large-jump first
moment, including when sigma<=1.

Choose R so that the failure probability up to time2h is at most
1/8, uniformly in N. Because the initial representatives lie in
[0,P), the displayed K_v and K_x contain the complete path on
that event. For a fixed compact initial position support,
enlarging K_x suffices and changes only a fixed volume constant.

## 3. Arbitrarily small phase sets retain a fixed occupation mass

A finite Radon probability carried by a Lebesgue-null circle set A
admits an open cover O_eta containing A with Lebesgue measure
at most eta. Thus mu(O_eta)=1. The open-set Portmanteau inequality
gives mu_N(O_eta)>=7/8 for every sufficiently large N.
Stationarity of the finite circle projection makes this bound
valid at each deterministic physical time.

At each time in(h,2h), intersecting the event in O_eta with
the confinement event loses at most1/8+1/8. Fubini consequently
gives occupation of E_eta at least3h/4. Since K_v meets a fixed
finite number of periods, its full spacetime Lebesgue measure
is bounded by a fixed constant times eta.

This directly contradicts any uniform modulus omega(|E|)->0.
It needs no weak convergence of kinetic path laws, no passage
through a discontinuous generator, and no transfer of a density
to a singular limit. A uniform L^p phase-density estimate, p>1,
would imply such a modulus by Holder and is therefore excluded.

## 4. Limits of the conclusion

The output includes velocity. Projecting E_eta onto(t,x)
does not give a small spatial set, so CFR's spatial density
estimate is untouched. An upper phase occupation bound is also
not the repository's bounded-classical-solution Hölder target.
Indeed this entire position-independent family lies in the
already target-closed XIH class.

The obstruction concerns uniform estimates over the stated
initial probability class; it does not assert failure for one
fixed Student receiver or for the special synchronized native
failure population. No additional claim of a classical PDE
counterexample, colored overlap failure or Markov-selection
nonuniqueness is used.

The failed Fourier extension is consistent with this exact
obstruction: integrating the additional terminal velocity
frequency absorbs the moving time slab. This observation is
a diagnosis of the proposed estimate, not an independent
counterexample construction.

This audit was saved directly through the authorized GitHub
connector after the local execution environment became
unavailable.
