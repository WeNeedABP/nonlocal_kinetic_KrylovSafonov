# Actual pair crossing traces have a positive time concentration exponent

Date: 2026-11-01. Author: `/root/direct_route`.
Status: complete candidate; independent audit requested. This improves
the actual pair trace from bounded mass to a uniform time-Frostman
bound. It does not prove absolute continuity in time or domination
by arbitrary one-particle source occupation.

Inputs read: `carrier_packing_actual_pair_crossing_trace.md`, blob
`3463705e49d653eba0b25f20d79f5cef673aab17` (PCT), independently
audited in `direct_actual_pair_crossing_audit.md`; and the complete
inherited terminal projection theorem PTC, blob
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.

## PTF1. Statement

Work in d=1 with the actual stable kinetic hypotheses of PCT and now
also the positive stable lower bound. Take two independent copies,
put D=X-X' and W=V-V', and fix B>=1, p>2, and a buffer a0>0.
Choose a PTC spatial projection exponent 0<beta<1. For any interval
I=[a,a+h] in [a0,T], any real level z, and any delta>0,

    delta^(-1) E integral_I
      1_(z<D_t<z+delta)1_(|V_t|,|V'_t|<=B)(W_t)_+^p dt
                       <=C h^theta,
    theta=min(beta,p-2)>0.                            (PTF1)

Constants depend on the displayed structural parameters and buffer,
but not on z, delta, I, or the initial probability. The opposite
orientation satisfies the same estimate. A harmless increase of C
pays interval lengths h>=1.

Consequently every weak time-measure limit of these traces on a
buffered interval satisfies mu(I)<=C |I|^theta. It has no time atoms,
annihilates sets of Hausdorff theta measure zero, and has finite
q-energy for every 0<q<theta.

## PTF2. A short-interval upcrossing estimate from quadratic variation

Use PCT's bounded increasing transform psi_B and write on I

    Y=psi_B(V)-psi_B(V')=Y_a+N+Q.

The transformed martingale has predictable quadratic variation rate
bounded by a structural C_B, and Q has variation rate at most C_B.
Both facts follow from the squared transformed jump increment bound
and the symmetric-generator drift bound in PCT2.

For upcrossings from Y<=0 to Y>=c, let [alpha_i,beta_i] be successive
buy-low/sell-high holding intervals, censored at the right endpoint
of I and stopped after any fixed finite number of cycles. Include
the last unfinished holding interval if one exists. They are
disjoint stopping-time intervals in I. Each completed gain obeys

    c^2<=(Y_(beta_i)-Y_(alpha_i))^2
       <=2(N_(beta_i)-N_(alpha_i))^2
          +2(Q_(beta_i)-Q_(alpha_i))^2.

Bound the sum of squares over completed crossings by the
nonnegative sum over ALL censored holding intervals. Martingale
isometry on those disjoint stopping intervals gives

    E sum_i (N_(beta_i)-N_(alpha_i))^2
        =E integral_(union_i (alpha_i,beta_i]) d<N>
        <=C_B h.

Applying isometry only to intervals multiplied by the future event
that their crossing completes would not be legitimate. Including
the last unfinished interval avoids that error. The drift increments satisfy
sum_i (Delta_i Q)^2<=Var_I(Q)^2<=C_B^2 h^2. Monotone passage in
the number of completed crossings therefore proves

    E U_c(Y;I)<=C_B(h+h^2)/c^2.                      (PTF2)

Jumps at a purchase time are excluded from its holding increment,
as required by the predictable trading convention; sale jumps are
included. Overshoots only improve the lower gain c. This is valid
with any initial Y_a and requires no moment of V itself.

Combining PTF2 for h<=1 with PCT's bound C_B/c gives

    E U_c(Y;I)<=C_B min(c^(-1),h c^(-2)).            (PTF3)

## PTF3. The first transverse crossing has a small probability

For a fixed spatial level y, let C_y(I) be the event that D has at
least one positive-derivative crossing of y during I at which both
velocities have magnitude at most B. The actual conditional stable
maximal estimate gives

    P(sup_I |V_t-V_a|>B or sup_I |V'_t-V'_a|>B)<=C_B h. (PTF4)

On the complementary event, a crossing in the bounded patch implies
|V_a|,|V'_a|<=2B. Hence both velocities stay at most 3B throughout
I, and |D_t-D_a|<=6Bh. A crossing of y then requires
|D_a-y|<=6Bh.

The copies are independent. Conditioning on X'_a and using the
one-copy PTC bound, uniformly for a>=a0, yields

    sup_y P(|D_a-y|<=6Bh)<=C_B h^beta

for small h; the remaining bounded h range is paid by increasing C.
Thus

    sup_y P(C_y(I))<=C_B(h^beta+h).                  (PTF5)

The crossing event is used only in this elementary probability
inclusion. It is not inserted into a jump compensator or treated
as a predictable source label.

## PTF4. Coarea, first crossing, and all later crossings

Let N_y(c;I) count the positive transverse level crossings with
relative speed above c and both velocities in the B patch. The
same pathwise ordering argument as PCT gives the sharper form

    N_y(c;I)<=1_(C_y(I))+U_c(Y;I).                   (PTF6)

Indeed all crossings after the first require a negative relative
velocity somewhere between successive crossings, hence an
upcrossing of the monotone transformed Y before the next one.

The area formula gives the weighted level density

    F_I(y)=sum_(t in I:D_t=y,D'(t)=W_t>0)
                 1_(|V_t|,|V'_t|<=B) W_t^(p-1)

for almost every y. With c_n=B2^(-n), PTF6 implies

    E F_I(y)
       <=C_(B,p) P(C_y(I))
          +C_(B,p) sum_(n>=0)c_n^(p-1)
                              min(c_n^(-1),h c_n^(-2)). (PTF7)

Split the sum at c_n approximately h. The smaller c_n contribute
O(h^(p-2)). The larger c_n contribute respectively

    O(h^(p-2)),       2<p<3,
    O(h log(e/h)),    p=3,
    O(h),            p>3.

Since beta<1, combining this with PTF5 bounds PTF7 by
C h^min(beta,p-2), including p=3. This is uniform in y. Integrate
over y in (z,z+delta), divide by delta, and use the area formula to
obtain PTF1.

## PTF5. Weak limits and exact scope

The uniform interval estimate passes to weak limits: first apply
Portmanteau to open intervals inside a slightly larger buffered
time interval, then enlarge closed intervals by arbitrarily small
amounts. This also handles endpoints of the final compact strip.
The resulting Frostman bound gives absence of atoms and annihilation
of Hausdorff-theta-null sets by interval covers.

For q<theta, the near-diagonal q-energy is bounded by the dyadic
estimate

    sup_t integral_(|t-u|<=1)|t-u|^(-q)mu(du)
                      <=C sum_(j>=0)2^(j(q-theta))<infinity.

The far part is paid by finite mass. These are properties of the
time marginal of the pair trace. A positive Frostman exponent below
one does not imply time absolute continuity.

In particular, no estimate C rho(F)^alpha for arbitrary Borel
one-particle source sets F is proved. Such a set can be irregular
in time and phase, and its values at crossing times are not fixed
by its ordinary occupation representative. PTF supplies an actual
quantitative time regularity constraint on the trace while retaining
that main remaining source-weight obligation.
