# Audit of the kinetic-action height obstacle

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `notes/challenge_kinetic_action_height_obstacle_pointwise_contacts.md`,
exact blob **`ead4a038a004af0d431dc3bf3bbd784ee19cbd1a`**.
Verdict: **NO_GAP_FOUND in its stated finite-grid and contact scope**.

I supplied the HSC antecedent and the suggestion to distinguish the two
action costs. This audit independently reconstructs the candidate's new
common-grid construction, contact algebra and receiving comparison; it
does not claim independent origin of all inputs.

## 1. Calendar boundary, attainment, and actual terminal reward

The common grid is essential and is used correctly. A surviving physical
segment or kinetic auxiliary observation advances calendar time by h;
a pure velocity observation leaves it at the same grid point. Therefore
every live candidate contact has t<=T-h. Its kinetic competitor still
has a full nominal length h, including at t=T-h, where the actual
receiver at T is terminal. There is no shortened last step to which a
full-length contact-generator comparison is incorrectly applied.

The finite-list kernel maps nonnegative values bounded by F to finite
values because the stated full receiver growth makes its individual
stopped F reward integrable. The decreasing iteration has a Borel limit
and finite-list minimizers. With positive costs, the selected continuation
policy has mean operational duration bounded by S/min(q_r,q_t). Every
nonfinal observation has duration h; hence its number is integrable and
the survivor probability tends to zero. The terminal/surviving split is
exactly the HSC argument: terminal F contributions increase monotonically,
while the surviving S contribution is bounded by H times that probability.
This proves K5 with the unbounded actual receiver, including a true exit
within an observation. The physical mesh then has at most N advancing
physical segments, so inserting the attained excursions is finite almost
surely.

## 2. Original, rather than obstacle, contact tests

At S=F, the inequalities `F<=T_I S<=T_I F` and their kinetic analogue
justify testing the ORIGINAL F by stopped Dynkin. The fixed-stage buffers
and full operator moduli make the errors uniform as the common h tends
to zero. Both errors may tend to zero along the same h; no incompatible
ordering of two independent meshes is required. Finite excess-mark cells
remain fixed before this final choice.

The possible almost-everywhere original source is handled with the
continuous extremal inequality. In particular, the candidate never reads
an arbitrary representative of a measurable coefficient at a singular
contact. The native classical data supply the stronger pointwise source.

## 3. Signs and constants in the pointwise bound

Writing P,N for the full paired curvature signs, the residual test gives
`M N<=q_r+e_r+eta0 P`. Combining this with
`YF+lambda P-Lambda N<=C` yields

    (Y+L_c)F<=C+q_r+e_r-eta1 P.

Subtracting the lower kinetic test yields
`r(P-N)<=C+q_r+q_t+e_r+e_t-eta1 P`, where r=(1-epsilon)c.
The displayed upper bound on N implies

    P-N >= (1-eta0/M)P-(q_r+e_r)/M.

Thus the positive denominator in K8 and every error coefficient there
are correct. In particular, eta0<M follows from eta0<lambda-c<=Lambda-c.
The lower and upper material bounds in K9 then follow respectively from
the kinetic lower test and the original extremal upper source. Neither
bound is extended to an off-contact continuation state.

## 4. Height, clock, and pointwise receiver geometry

The signed telescope uses the original source only on physical segments
and the exact value drop on both auxiliary types. It gives K11 with
both costs on the left. Calendar time is T_p+U_t, whereas operational
time is T_p+U_t+U_r. Consequently

    E U_op <= T+K/q_r
             =2T+(H0+C T+error)/q_r,

and the bound is independent of q_t. Also E U_t<=K/q_t. The uniform
stable floor and upper bound are retained in all modes, so the CTS
operational assumptions apply with the actual calendar speed 0 or 1.
The native choice q_r=C0+1 closes the stated radius/height order.

For the fixed far receiving ball, nonnegativity of the opposite receiver
gives `F(v+w)<=positive_part(delta_w^2 F)+2F(v)`. Its weighted integral
is bounded by the full P contact bound; finite mark lengths permit the
displayed unweighted receiver average. Applying the asynchronous native
comparison to the same receiver gives K14. For a fixed right-hand bound
A and alpha A<=1/2, it implies `D_R>=exp(-2A)` whenever D_R<=1.
This verifies the positive contact-projection separation, including its
dependence on q_t.

## 5. Scope

The kinetic auxiliary interval can advance the base through a crossing
while remaining off contact. The bounds just verified give no original
upper source for S there and no original contact curvature bound for F
there. The exceptional duration bound K/q_t is too weak, by itself, to
exclude crossing through a contact gap as small as exp[-C(H+q_t+1)].
The candidate states this limitation explicitly. Its scalar crossing
application is understood in the stated d=1, completed-path setting of
CTS/NHC; it is not phase meeting or positive occupation overlap.

No source edit is requested.
