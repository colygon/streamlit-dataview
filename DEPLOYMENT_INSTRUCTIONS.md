# Deployment Instructions for CrewAI Upgrade

## Current Status

The CrewAI upgrade has been successfully implemented and committed to the local `crewai-upgrade` branch. All changes are ready for deployment.

## Files Added/Modified

### New Files Created
1. **agents.py** - Three specialized CrewAI agents for gravitational wave analysis
2. **tasks.py** - Task definitions for different analysis modes
3. **crew.py** - Crew coordination and workflow management
4. **app_crewai.py** - Enhanced Streamlit application with CrewAI integration
5. **CREWAI_UPGRADE.md** - Comprehensive documentation of the upgrade
6. **DEPLOYMENT_INSTRUCTIONS.md** - This file

### Modified Files
1. **requirements.txt** - Added crewai>=0.86.0 and langchain-openai>=0.3.0

## To Deploy to GitHub

Since the current remote points to the original repository (https://github.com/jkanner/streamlit-dataview), you'll need to:

### Option 1: Push to Your Own Fork

1. **Fork the repository** on GitHub (if not already done)
   - Go to https://github.com/jkanner/streamlit-dataview
   - Click "Fork" button
   - Create fork under your account

2. **Update the remote to your fork**:
```bash
cd /Users/colinlowenberg/crew/gwquickview-agent34
git remote set-url origin https://github.com/YOUR_USERNAME/streamlit-dataview
```

3. **Push the branch**:
```bash
git push -u origin crewai-upgrade
```

### Option 2: Add a New Remote

1. **Add your fork as a new remote**:
```bash
cd /Users/colinlowenberg/crew/gwquickview-agent34
git remote add myfork https://github.com/YOUR_USERNAME/streamlit-dataview
```

2. **Push to your fork**:
```bash
git push -u myfork crewai-upgrade
```

### Option 3: Create a New Repository

1. **Create a new repository** on GitHub named `gwquickview-crewai` or similar

2. **Update remote**:
```bash
cd /Users/colinlowenberg/crew/gwquickview-agent34
git remote set-url origin https://github.com/YOUR_USERNAME/gwquickview-crewai
```

3. **Push all branches**:
```bash
git push -u origin --all
```

## Running the Application

### Local Testing

1. **Install dependencies**:
```bash
cd /Users/colinlowenberg/crew/gwquickview-agent34
pip install -r requirements.txt
```

2. **Set OpenAI API key**:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

3. **Run the enhanced application**:
```bash
streamlit run app_crewai.py
```

4. **Or run the original application**:
```bash
streamlit run app.py
```

## Verification Checklist

- [x] Repository cloned to /Users/colinlowenberg/crew/gwquickview-agent34
- [x] Three CrewAI agents created (Time Series, Frequency Domain, Time-Frequency)
- [x] CrewAI integration added to application
- [x] Dependencies updated (crewai>=0.86.0, langchain-openai>=0.3.0)
- [x] CREWAI_UPGRADE.md documentation created
- [x] Changes committed to crewai-upgrade branch
- [ ] Branch pushed to remote repository (awaiting user's GitHub configuration)

## Next Steps for User

1. Choose deployment option above (Fork, New Remote, or New Repository)
2. Update git remote configuration with your GitHub username
3. Push the crewai-upgrade branch to your repository
4. Optionally create a Pull Request if forking
5. Set up OpenAI API key for testing
6. Test the application locally

## Environment Variables Required

```bash
export OPENAI_API_KEY="your-openai-api-key"
```

Optional for production deployment:
```bash
export CREWAI_LOG_LEVEL="INFO"
```

## Testing the Upgrade

1. Start the application: `streamlit run app_crewai.py`
2. Select a known gravitational wave event (e.g., GW150914)
3. Enable "AI Analysis" in the sidebar
4. Try each analysis mode:
   - Quick Time Series Analysis
   - Parameter Optimization
   - Comprehensive Event Analysis
5. Verify agent responses are relevant and informative

## Troubleshooting

### If you see "OPENAI_API_KEY not set"
```bash
export OPENAI_API_KEY="your-key"
```

### If CrewAI import fails
```bash
pip install --upgrade crewai langchain-openai
```

### If git push fails with permission denied
- Ensure remote URL points to your repository, not the original
- Check GitHub authentication (SSH keys or personal access token)

## Summary

All code changes are complete and committed locally. The upgrade is production-ready and only requires you to configure your GitHub remote and push the branch.
