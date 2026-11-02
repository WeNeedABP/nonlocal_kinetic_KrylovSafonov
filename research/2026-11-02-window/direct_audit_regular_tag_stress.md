# Independent audit of the regular tagged stress limit

Date: 2026-11-02. Auditor: /root/direct_contact.
Frozen source: `current_regular_tag_stress_identification.md`,
`504374b10e898d9c09f672803530fa7db929093d` (RTS1--4).

**Verdict: NO_GAP_FOUND under the stated AGT/EAF regular-component and
fixed-age moment premises.** The derivative commutator is correctly
retained. Limits on a regular component have AGT's actual-root latent
selection and exhaustion meaning; they are not obtained by testing a
prelimit graph indicator.

The identity `2 sigma_T=(p_T+a pi)/D` is exact in the common posterior.
AGT traces `a pi/D` to `a_0 sigma`, while the actual tagged pair clock
and EAF give `2 sigma_T ->(a_0+b_0)sigma`. Subtraction therefore proves
`p_T/D ->b_0 sigma` and the signed stress `(b_0-a_0)sigma`. Both positive
pieces are bounded by `2 sigma_T`, so the stated source-pressure
variation payment is legitimate; the stress is not asserted to vanish.

For the vector identity, the common posterior gives
`b_(TV)=ac+qj` and `j_(TV)=cj+p_T`. Substitution in
`K_f=b_f(delta,beta)+j_f(-beta,alpha)` immediately gives RTS5. More
explicitly its components can be organized as

 qj(delta,beta)=Cov(T,V)[(1+pi)/D,c/D],
 p_T(-beta,alpha)=(p_T/D)(-c,1)+(0,q p_T/D).

The ordinary terms with coefficient `1/D` vanish by ordinary
conditional-moment recovery, with second moments paying the factor c.
The pressure term `sigma Cov(T,V)` vanishes on each regular component
by AGT (or by AGT's posterior-variance trace and bounded-tag
Cauchy--Schwarz). For bounded nonnegative T, `p_T<=L pi`, so the last
q term vanishes globally after chart integration by CPP's
`integral q pi ->0`.

Finally `p_T/D ->b_0 sigma` and AGT's posterior velocity trace, with
PWM uniform integrability for the velocity factor, identify the
remaining vector as `b_0 sigma(-u,1)`. On pressure-bearing regular
points PPA gives `alpha=J`, `beta=uJ`; its physical time projection
is therefore zero. No division by q is used.

For uncapped fixed-h labels, the conclusion is correctly stated with
the corresponding positive pressure and ordinary count/velocity tail
payments. Passing the vector requires the velocity-weighted tail as
well as the scalar tag tail; this is included in that stated premise.
It is not a theorem for an arbitrary unbounded tag.

The aligned affine source satisfies
`g_(TV)-c g_T=-kappa qj`. Its term multiplied by J tends to zero at
fixed h by the ordinary convergence just used. Product differentiation
of the remaining vector leaves `-grad c dot K_T` exactly as in RTS9.
Neither finite variation of the vector nor the stress identification
bounds that derivative or proves normality. The source/observation
limits must keep h fixed at this step; no simultaneous rate is claimed.
