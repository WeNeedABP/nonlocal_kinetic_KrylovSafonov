# Independent audit of the transported-cap full-history obstruction

Date: 22 November 2026.
Reviewer: /root/proof_challenge.
Source: BHF35, exact Git blob
**5466f7ec33b01239d921bec62b4aaf1e4129b0f4**.
Verdict: **NO_GAP_FOUND in the explicitly transported-profile class.**

I read the complete predecessor 2df4ed432b77bac142da722212c645de141624e2.
I requested the explicit nonnegative source-bound premise used in H11.
The current delta states C>=0 integrable and changes no calculation.
The original TSL35 calibration 655b82ee1bb8f417c61dbd4fc0791d13c7cedf3b
was authored by this reviewer; the present result tests its missing
future-history premise rather than reinterpreting that calibration
as a native counterexample.

## Frozen profiles and complete receiver cost

For f_i(t,x,v)=F_i(x-tv), the material derivative is exactly zero.
At (x_i,0), the source height is its zero global minimum, so each
receiving increment is nonnegative and J_i=L_1 f_i there.
Evenness and the change of variables y=x_i-tw give

    L_(q_i) f_i+delta J_i
      >=(a+delta)t^sigma int F_i(y)c_(d,sigma)
                                    |y-x_i|^(-d-sigma)dy.

The coefficient a+delta is correct. There is no discarded small
mark or receiving tail. Smoothness at a nonnegative minimum gives
the required quadratic core, and bounded profiles give the full
tail integrability for every sigma<2.

On the ball centered at the midpoint with radius D,
both distances to the minima are at most 3D/2. The sum of profiles
is at least H. Multiplying this common kernel lower bound by the
ball's volume gives exactly c_* H D^-sigma with the stated c_*.
The upper source at both minima therefore forces H6 and H7.
The two rows may indeed differ; only their common lower bound is used.

## Time-varying minima and the signed cumulative debit

For F_i(t,x-tv), the material derivative is partial_t F_i.
Under the stated minimum-envelope regularity, m_i is absolutely
continuous and, at its differentiability times, partial_t F_i at
any minimizing point equals m_i'. No derivative of the minimizing
selection is taken.

All velocity increments at that minimum are nonnegative, hence
m_i'<=C. With the now-explicit C>=0 premise, this yields the uniform
bound m(t)<=m(0)+2 A_h for every t<=h.

On the common ball of radius D_* the sum of subtracted profiles
is at least H-m(t), while both kernels have the same stated lower
bound. Thus H12 follows with the full material derivatives retained.
If B_h<=H/2, integration gives

    cost <=m(0)-m(h)+2 A_h<=m(0)+2 A_h.

This proves H13. Negative variation of the minima has not been
discarded or assumed absent. With zero initial minima and C<=C_0,
the factor h on the right cancels one power of h and recovers
the H^-1/sigma horizon restriction.

## Exact scope

This is a genuine use of the complete upper source over a future
calendar interval, and quantitatively explains why zero instantaneous
velocity birth in transported spatial caps does not persist on a
fixed native horizon at growing H.

It does not identify a general native cap with a transported spatial
profile, bound arbitrary minimizing-point separations, or transfer
the source to an observed/modified law. For a general kinetic field,
velocity reception at different spatial sources does not share the
single spatial profile used in the proof. That distinction remains
essential.

This audit was preserved directly as a GitHub blob during the
observed execution-environment outage; no local save or ref update
is claimed.
